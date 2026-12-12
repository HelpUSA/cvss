#!/usr/bin/env python3
"""Read-only audit of tracked Markdown and identical Git blobs; no changes to repo."""
from __future__ import annotations
import argparse
import collections
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
import subprocess
from urllib.parse import unquote

def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args])

def audit(root, ref):
    records = []
    for entry in git(root, "ls-tree", "-r", "-l", "-z", ref).split(b"\0"):
        if not entry:
            continue
        meta, path = entry.split(b"\t", 1)
        mode, typ, sha, size = meta.decode("ascii").split()
        if typ == "blob":
            records.append({"path": path.decode("utf-8", "surrogateescape"),
                            "sha": sha, "bytes": int(size), "mode": mode})
    paths = {r["path"] for r in records}
    duplicates = collections.defaultdict(list)
    for r in records:
        duplicates[r["sha"]].append(r["path"])
    notes = []
    for vault in ("docs/", "book-3/docs/"):
        scoped = sorted(p for p in paths if p.startswith(vault) and p.lower().endswith(".md"))
        by_name = collections.defaultdict(list)
        for p in scoped:
            by_name[PurePosixPath(p).stem.casefold()].append(p)
        for p in scoped:
            try:
                text = git(root, "show", f"{ref}:{p}").decode("utf-8")
            except UnicodeDecodeError:
                notes.append({"path": p, "invalid_utf8": True})
                continue
            issues, fence, heads, encoding = [], None, 0, 0
            for no, line in enumerate(text.splitlines(), 1):
                marker = re.match(r"^\s{0,3}(\x60{3,}|~{3,})", line)
                if marker:
                    token = marker.group(1)
                    if fence is None:
                        fence = token
                    elif token[0] == fence[0] and len(token) >= len(fence):
                        fence = None
                    continue
                if fence is not None:
                    continue
                heads += bool(re.match(r"^#\s+", line))
                encoding += bool(re.search(r"[ÃÂâ][\x80-\xbf\u0152\u0153\u0160\u0161\u0178\u017d\u017e\u0192\u2013-\u203a\u20ac\u2122]", line))
                line = re.sub(r"\x60+[^\x60]*\x60+", "", line)
                for match in re.finditer(r"\[\[([^\]|#]+)(?:#[^\]|]+)?(?:\|[^\]]+)?\]\]", line):
                    target = match.group(1).strip()
                    if not target:
                        continue
                    stem = re.sub(r"\.md$", "", target, flags=re.I)
                    if "/" not in stem:
                        matches = by_name.get(stem.casefold(), [])
                    else:
                        rel = posixpath.normpath(posixpath.join(posixpath.dirname(p), stem + ".md"))
                        absolute = posixpath.normpath(vault + stem + ".md")
                        matches = sorted({q for q in scoped if q.casefold() in {rel.casefold(), absolute.casefold()}})
                    if len(matches) != 1:
                        issues.append({"line": no, "target": target, "kind": "ambiguous" if matches else "missing_candidate", "matches": matches})
                for match in re.finditer(r"!?\[[^\]]+\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)", line):
                    target = match.group(1).split("#", 1)[0]
                    if not target or re.match(r"^[a-z][a-z0-9+.-]*:|^//", target, re.I):
                        continue
                    path = posixpath.normpath(posixpath.join(posixpath.dirname(p), unquote(target)))
                    if path not in paths and not any(q.startswith(path + "/") for q in paths):
                        issues.append({"line": no, "target": target, "kind": "missing_candidate"})
            notes.append({"path": p, "h1": heads, "frontmatter": text.startswith("---\n"), "mojibake_lines": encoding, "issues": issues})
    return {"ref": ref, "commit": git(root, "rev-parse", ref).decode().strip(),
            "tracked_blobs": len(records), "duplicate_groups": {k:v for k,v in duplicates.items() if len(v)>1},
            "notes": notes, "method": "Heuristic candidates only; no content or dependency proof. Anchors, aliases and complex links not fully validated."}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--ref", default="HEAD")
    args = parser.parse_args()
    print(json.dumps(audit(args.root, args.ref), ensure_ascii=True, indent=2))

if __name__ == "__main__":
    main()
