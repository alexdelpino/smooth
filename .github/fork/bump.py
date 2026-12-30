#!/usr/bin/env python3
"""Fork version scheme: upstream X.Y.Z -> fork X.Y.(Z*10+1), so fork fixes
can use Z*10+2..9 and the next upstream always sorts higher.
Usage: bump.py <upstream-tag> [notes-file]"""
import re, sys, pathlib
tag = sys.argv[1].lstrip('v')
m = re.fullmatch(r'(\d+)\.(\d+)\.(\d+)', tag)
if not m: sys.exit(f'bad tag {tag}')
fork = f"{m[1]}.{m[2]}.{int(m[3])*10+1}"
root = pathlib.Path(__file__).resolve().parents[2]
cargo = root/'Cargo.toml'; t = cargo.read_text()
t, n = re.subn(r'^version = "[^"]+"', f'version = "{fork}"', t, count=1, flags=re.M)
assert n == 1; cargo.write_text(t)
lock = root/'Cargo.lock'; t = lock.read_text()
t = re.sub(r'(name = "smooth-[^"]+"\nversion = )"[^"]+"', rf'\g<1>"{fork}"', t)
lock.write_text(t)
notes = pathlib.Path(sys.argv[2]).read_text().strip() if len(sys.argv) > 2 else ''
ch = root/'CHANGELOG.md'; t = ch.read_text()
if f'\n## {fork}\n' not in t:
    section = f"## {fork}\n\nFork build on upstream {tag}, with Alex's mod (wheel volume, layout, chevron, calendar).\n"
    if notes: section += f"\n{notes}\n"
    t = re.sub(r'(\n## )', f"\n{section}\\1", t, count=1)
    ch.write_text(t)
(root/'.github/fork/upstream.txt').write_text(f'v{tag}\n')
print(fork)
