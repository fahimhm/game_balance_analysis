#!/usr/bin/env python3
"""Fail if this repo mentions anything from the unannounced project.

The rules live in .secrecy/config.json, which is gitignored: a committed
blocklist would itself be the leak. The blocklist is rebuilt from the private
source on every run and is never written to disk.

Config keys:
  source      absolute path of the private project (only read)
  extractors  list of {name, glob, and one of: tsv_column | regex | filename}; filename rules may
              strip a prefix with a regex
  extra       more terms to block
  anywhere    terms to block even inside or split across words
  exceptions  approved harmless terms (reported in the summary)

Matching ignores case, accents, punctuation, plurals and camelCase, and works
across line breaks. File names and commit messages are scanned too.

Exit codes: 0 = no hits, 1 = hits, 2 = the check could not run properly.
Run from anywhere:  python3 tools/secrecy_check.py
"""
import argparse
import csv
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

SKIP_DIRS = {".git", ".secrecy", ".venv", "__pycache__", ".ipynb_checkpoints"}


def stop(message):
    print("CHECK NOT VALID: " + message)
    sys.exit(2)


def words(text):
    """[(word, line number)], lower case, accents removed, camelCase split."""
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c))
    text = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", " ", text)
    out, line, position = [], 1, 0
    for m in re.finditer(r"[^\W_]+", text):
        line += text.count("\n", position, m.start())
        position = m.start()
        out.append((m.group().lower(), line))
    return out


def key(term):
    return tuple(w for w, _ in words(term))


def variants(gram):
    """The words as written, plus singular forms of the last word."""
    yield gram
    last = gram[-1]
    for ending in ("es", "s"):
        if last.endswith(ending) and len(last) > len(ending) + 2:
            yield gram[:-1] + (last[: -len(ending)],)


def extract(source, rule):
    terms = set()
    for path in sorted(source.glob(rule["glob"])):
        if rule.get("filename"):
            terms.add(re.sub(rule.get("strip", "^$"), "", path.stem))
            continue
        text = path.read_text(encoding="utf-8")
        if "tsv_column" in rule:
            for row in csv.DictReader(text.splitlines(), delimiter="\t"):
                terms.add(row[rule["tsv_column"]] or "")
        else:
            for m in re.finditer(rule["regex"], text, re.M):
                terms.add(m.group(1))
    # "Name (note)" and "A - B" also block their parts.
    for term in list(terms):
        terms.update(re.split(r"\s+[-–·,]\s+|,\s+|[()]", term))
    return {t for t in terms if len("".join(key(t))) >= 3}


def build_blocklist(config):
    source = Path(config["source"])
    if not source.is_dir():
        stop("the private source folder was not found")
    blocked = {}
    for rule in config["extractors"]:
        terms = extract(source, rule)
        if not terms:
            stop("extractor '%s' found no terms" % rule["name"])
        for t in terms:
            blocked.setdefault(key(t), rule["name"])
    for t in config.get("extra", []):
        blocked[key(t)] = "extra"
    for t in config.get("exceptions", []):
        blocked.pop(key(t), None)
    return blocked


def repo_files(root):
    git = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-co", "--exclude-standard", "-z"],
        stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    if git.returncode == 0:
        names = [n for n in git.stdout.decode().split("\0") if n]
        return sorted(p for p in {root / n for n in names} if p.is_file())
    return sorted(p for p in root.rglob("*") if p.is_file()
                  and not SKIP_DIRS & set(p.relative_to(root).parts))


def scan(text, blocked, joined, longest, anywhere):
    found = words(text)
    for i, (word, line) in enumerate(found):
        for n in range(1, longest + 1):
            gram = tuple(w for w, _ in found[i:i + n])
            if len(gram) < n:
                break
            match = next((v for v in variants(gram) if v in blocked), None)
            if match:
                yield line, " ".join(match), blocked[match]
        if word in joined:
            yield line, word, "written as one word"
    squashed = "".join(w for w, _ in found)
    lines = [line for w, line in found for _ in w]
    for term in anywhere:
        for m in re.finditer(re.escape(term), squashed):
            yield lines[m.start()], term, "anywhere"


def main():
    parser = argparse.ArgumentParser(description="Scan the repo for private names.")
    here = Path(__file__).resolve().parent.parent
    parser.add_argument("--root", type=Path, default=here, help="folder to scan")
    parser.add_argument("--config", type=Path, default=here / ".secrecy" / "config.json")
    args = parser.parse_args()
    if not args.config.is_file():
        stop("no local config, see the notes at the top of this script")
    config = json.loads(args.config.read_text(encoding="utf-8"))

    blocked = build_blocklist(config)
    longest = max(len(k) for k in blocked)
    joined = {"".join(k) for k in blocked if len(k) > 1 and len("".join(k)) >= 6}

    anywhere = ["".join(key(t)) for t in config.get("anywhere", [])]

    hits, unread, count = [], [], 0
    for path in repo_files(args.root):
        name = str(path.relative_to(args.root))
        count += 1
        hits += [(name, "file name", t, r) for _, t, r in scan(name, blocked, joined, longest, anywhere)]
        data = path.read_bytes()
        try:
            if b"\0" in data:
                raise ValueError
            text = data.decode("utf-8")
        except ValueError:
            unread.append(name)
            continue
        if path.suffix == ".ipynb":
            # Encoded pictures are random letters. Treat them as images.
            text, pictures = re.subn(r'("image/[a-z]+": )"[A-Za-z0-9+/=\\n]*"', r'\1""', text)
            if pictures:
                unread.append(name + " (%d pictures inside)" % pictures)
        hits += [(name, "line %d" % n, t, r) for n, t, r in scan(text, blocked, joined, longest, anywhere)]
    history = subprocess.run(["git", "-C", str(args.root), "rev-list", "--all", "--format=%B"],
                             stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    if history.returncode == 0:
        hits += [("commit messages", "line %d" % n, t, r)
                 for n, t, r in scan(history.stdout.decode(), blocked, joined, longest, anywhere)]

    for hit in hits:
        print("HIT  %s, %s: '%s' (%s)" % hit)
    for name in unread:
        print("LOOK %s: not text, check it by eye" % name)
    print("%d hits | %d files | %d blocked terms | %d approved exceptions"
          % (len(hits), count, len(blocked), len(config.get("exceptions", []))))
    sys.exit(1 if hits else 0)


if __name__ == "__main__":
    main()
