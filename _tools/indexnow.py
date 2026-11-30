#!/usr/bin/env python3
"""Ping IndexNow (Bing, Yandex, Seznam, Naver…) with the public URLs changed between two commits.

  python3 _tools/indexnow.py <from-rev> [<to-rev>]   # default to-rev: HEAD; run right after the push goes live
  python3 _tools/indexnow.py --dry-run <from-rev>    # print the URLs, send nothing

Only pages in sitemap.xml plus llms.txt are sent. The key file at the site root proves ownership.
"""
import json, re, subprocess, sys, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOST = 'anfretechnologies.com'
SITE = f'https://{HOST}/'


def main():
    args = [a for a in sys.argv[1:] if a != '--dry-run']
    dry = '--dry-run' in sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    rng = f'{args[0]}..{args[1] if len(args) > 1 else "HEAD"}'
    files = subprocess.run(['git', 'diff', '--name-only', rng], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
    listed = set(re.findall(r'<loc>([^<]+)</loc>', (ROOT / 'sitemap.xml').read_text())) | {SITE + 'llms.txt'}
    urls = []
    for f in files:
        url = SITE + (f[:-len('index.html')] if f.endswith('index.html') else f)
        if url in listed:
            urls.append(url)
    if not urls:
        print('no listed page changed in', rng)
        return
    key = next(p.stem for p in ROOT.glob('*.txt') if re.fullmatch(r'[0-9a-f]{32}', p.stem))
    print(f'{len(urls)} URLs:\n  ' + '\n  '.join(urls))
    if dry:
        return
    body = json.dumps({'host': HOST, 'key': key, 'keyLocation': f'{SITE}{key}.txt', 'urlList': urls}).encode()
    req = urllib.request.Request('https://api.indexnow.org/indexnow', data=body,
                                 headers={'Content-Type': 'application/json; charset=utf-8'})
    with urllib.request.urlopen(req, timeout=30) as r:
        print('IndexNow answered HTTP', r.status)


if __name__ == '__main__':
    main()
