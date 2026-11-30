#!/usr/bin/env python3
"""Set every <lastmod> in sitemap.xml from its page's last git commit (today if the page has uncommitted changes).

  python3 _tools/sitemap_lastmod.py           # rewrite sitemap.xml in place, print what changed
  python3 _tools/sitemap_lastmod.py --check   # exit 1 if any lastmod is out of date (changes nothing)

Run before committing a site change. The folder starts with «_», so GitHub Pages (Jekyll) does not publish it.
"""
import datetime as dt, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = 'https://anfretechnologies.com/'


def page_file(loc):
    rel = loc[len(SITE):]
    return ROOT / (rel + 'index.html' if rel == '' or rel.endswith('/') else rel)


def last_date(path):
    rel = str(path.relative_to(ROOT))
    dirty = subprocess.run(['git', 'status', '--porcelain', '--', rel], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    if dirty:
        return dt.date.today().isoformat()
    out = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', rel], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    return out or dt.date.today().isoformat()


def main():
    check = '--check' in sys.argv[1:]
    sm = ROOT / 'sitemap.xml'
    text = sm.read_text(encoding='utf-8')
    stale = []

    def fix(m):
        loc, old = m.group(1), m.group(2)
        f = page_file(loc)
        if not f.exists():
            sys.exit(f'sitemap lists {loc}, but {f.relative_to(ROOT)} does not exist')
        new = last_date(f)
        if new != old:
            stale.append(f'{loc}: {old} → {new}')
        return m.group(0).replace(f'<lastmod>{old}</lastmod>', f'<lastmod>{new}</lastmod>')

    out = re.sub(r'<loc>([^<]+)</loc>\s*<lastmod>([^<]+)</lastmod>', fix, text)
    print('\n'.join(stale) or 'sitemap.xml is current')
    if check:
        sys.exit(1 if stale else 0)
    if out != text:
        sm.write_text(out, encoding='utf-8')


if __name__ == '__main__':
    main()
