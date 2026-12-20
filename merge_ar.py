"""Merge Arabic translation batches (JSONL ["english","arabic"]) into arabic.rs.

Existing entries are kept; a batch line whose English key is already present is
skipped, so batches can be re-run safely. New entries are appended just before
the table's closing `];`.
"""

import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ARABIC = os.path.join(HERE, "src", "desktop", "i18n", "arabic.rs")


def unescape(s):
    out = []
    i = 0
    while i < len(s):
        c = s[i]
        if c != "\\":
            out.append(c)
            i += 1
            continue
        n = s[i + 1] if i + 1 < len(s) else ""
        if n == "n":
            out.append("\n"); i += 2
        elif n == "t":
            out.append("\t"); i += 2
        elif n == "r":
            out.append("\r"); i += 2
        elif n == '"':
            out.append('"'); i += 2
        elif n == "\\":
            out.append("\\"); i += 2
        elif n == "0":
            out.append("\0"); i += 2
        elif n == "u" and i + 2 < len(s) and s[i + 2] == "{":
            j = s.index("}", i + 3)
            out.append(chr(int(s[i + 3:j], 16)))
            i = j + 1
        else:
            out.append(n); i += 2
    return "".join(out)


def existing_keys(text):
    keys = set()
    for line in text.splitlines():
        s = line.lstrip()
        if not s.startswith('("'):
            continue
        i = 2
        buf = []
        esc = False
        while i < len(s):
            c = s[i]
            if esc:
                buf.append("\\" + c); esc = False
            elif c == "\\":
                esc = True
            elif c == '"':
                break
            else:
                buf.append(c)
            i += 1
        keys.add(unescape("".join(buf)))
    return keys


def rust_literal(s):
    out = []
    for c in s:
        if c == "\\":
            out.append("\\\\")
        elif c == '"':
            out.append('\\"')
        elif c == "\n":
            out.append("\\n")
        elif c == "\t":
            out.append("\\t")
        elif c == "\r":
            out.append("\\r")
        else:
            out.append(c)
    return "".join(out)


def main():
    text = open(ARABIC, encoding="utf-8").read()
    have = existing_keys(text)
    added = []
    seen = set()
    for path in sorted(glob.glob(os.path.join(HERE, "ar", "ar_batch*.txt"))):
        for line in open(path, encoding="utf-8"):
            line = line.rstrip("\n")
            if not line.strip():
                continue
            en, sep, ar = line.partition(" ||| ")
            if not sep:
                raise SystemExit(f"{path}: no separator in: {line[:60]}")
            en, ar = en.strip(), ar.strip()
            if en in have or en in seen:
                continue
            seen.add(en)
            added.append((en, ar))
    if not added:
        print("nothing new")
        return
    lines = "".join(
        f'    ("{rust_literal(en)}", "{rust_literal(ar)}"),\n' for en, ar in added
    )
    marker = "\n];"
    at = text.rfind(marker)
    if at < 0:
        raise SystemExit("could not find the table's closing ];")
    text = text[:at] + "\n" + lines.rstrip("\n") + text[at:]
    open(ARABIC, "w", encoding="utf-8", newline="\n").write(text)
    print(f"added {len(added)} translations (total {len(have) + len(added)})")


if __name__ == "__main__":
    main()
