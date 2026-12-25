#!/usr/bin/env python3
"""Walk a public Google Drive folder by scraping its HTML listing. Read-only, no eval."""
import re, sys, subprocess, pathlib, time

SSK = re.compile(r"ssk='\d+:\w+:([A-Za-z0-9_-]{25,44})-0-\d+'")
LAB = re.compile(r'aria-label="([^"]{2,120}?) (Shared folder|Markdown|PDF|Text|Shared)"')


def fetch(url):
    return subprocess.run(['curl', '-sL', '--max-time', '60', url],
                          capture_output=True, text=True, errors='replace').stdout


def listing(folder_id):
    """Return [(name, kind, id)] for one folder."""
    h = fetch(f'https://drive.google.com/drive/folders/{folder_id}')
    ids = [(m.start(), m.group(1)) for m in SSK.finditer(h)]
    out, seen = [], set()
    for m in LAB.finditer(h):
        name, kind = m.group(1), m.group(2)
        if name in seen:
            continue
        prev = [i for p, i in ids if p < m.start()]
        if prev:
            seen.add(name)
            out.append((name, kind, prev[-1]))
    return out


def walk(folder_id, dest, depth=0):
    dest.mkdir(parents=True, exist_ok=True)
    for name, kind, fid in listing(folder_id):
        safe = re.sub(r'[/\\]', '_', name)
        if kind == 'Shared folder':
            print('  ' * depth + f'[dir ] {name}')
            walk(fid, dest / safe, depth + 1)
            time.sleep(0.3)
        else:
            target = dest / safe
            url = (f'https://drive.usercontent.google.com/download'
                   f'?id={fid}&export=download&confirm=t')
            subprocess.run(['curl', '-sL', '--max-time', '60', '-o', str(target), url],
                           check=False)
            size = target.stat().st_size if target.exists() else 0
            print('  ' * depth + f'[file] {name}  ({size} B)')
            time.sleep(0.3)


if __name__ == '__main__':
    walk(sys.argv[1], pathlib.Path(sys.argv[2]))
