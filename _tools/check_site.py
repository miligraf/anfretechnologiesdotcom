#!/usr/bin/env python3
"""Site check for one app folder or the whole site. Read-only. Needs Playwright (on this Mac: Hermes' venv).
  ~/.hermes/hermes-agent/venv/bin/python _tools/check_site.py vineyard-sim      # one app's ten pages
  ~/.hermes/hermes-agent/venv/bin/python _tools/check_site.py --all             # every page in the sitemap, plus 404, privacy, terms and the games' privacy pages
Run before committing a site change (with sitemap_lastmod.py). Written 2026-12-02, when 25 of 33 pages scrolled sideways at 320 px
and the localized pages had four FAQ entries against the English seven.
Checks per page: JSON-LD parses; FAQPage JSON-LD (if present) says exactly what the visible FAQ says; FAQ count;
sideways scroll at 320 and 390 px with every <details> open (prints the elements that stick out); on a game page, the Smart App
Banner tag carries the app id of the page's store links. Once per run: llms.txt's «Last updated» is not older than the newest
English game page (its last commit, or today if uncommitted), the rule the portfolio's studio_site_health.py applies after the push.
Exit 1 if any FAIL line was printed."""
import html, json, os, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.dont_write_bytecode = True
from sitemap_lastmod import last_date
ROOT = Path(__file__).resolve().parent.parent
JS = """() => { document.querySelectorAll('details').forEach(x => x.open = true);
 const W = document.documentElement.clientWidth; const out = [];
 for (const e of document.querySelectorAll('body *')) { const r = e.getBoundingClientRect();
   if (r.width > 0 && r.right > W + 1 && ![...e.children].some(c => c.getBoundingClientRect().right > W + 1))
     out.push(e.tagName + '.' + e.className + ' right=' + Math.round(r.right) + ' "' + (e.innerText||'').slice(0,28) + '"'); }
 return {over: document.documentElement.scrollWidth - W, els: out.slice(0,4)}; }"""
norm = lambda t: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', t))).strip()
def pages(arg):
    if arg == '--all':
        locs = re.findall(r'<loc>https://anfretechnologies.com/([^<]*)</loc>', (ROOT/'sitemap.xml').read_text())
        extra = [ROOT/'404.html', ROOT/'privacy.html', ROOT/'terms.html'] + sorted(ROOT.glob('apps/*/privacy*.html'))   # not in the sitemap
        return [ROOT/(l + 'index.html' if l == '' or l.endswith('/') else l) for l in locs] + extra
    return sorted((ROOT/'apps'/arg).glob('index*.html'))
fails = 0
def fail(msg):
    global fails; fails += 1; print('  FAIL', msg)
ps = pages(sys.argv[1]); counts = {}
with sync_playwright() as pw:
    b = pw.chromium.launch(); p320 = b.new_page(viewport={'width': 320, 'height': 800}); p390 = b.new_page(viewport={'width': 390, 'height': 844})
    for f in ps:
        s = f.read_text(); rel = str(f.relative_to(ROOT)); print(rel)
        blocks = []
        for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
            try: blocks.append(json.loads(m))
            except Exception as e: fail(f'JSON-LD does not parse: {e}')
        vis = [(norm(q), norm(a)) for q, a in re.findall(r'<summary>(.*?)</summary>\s*<p>(.*?)</p>', s, re.S)]
        counts[rel] = len(vis)
        faq = [x for x in blocks if isinstance(x, dict) and x.get('@type') == 'FAQPage']
        feats = [len(x.get('featureList', [])) for x in blocks if isinstance(x, dict) and 'featureList' in x]
        if faq:
            ld = [(norm(e['name']), norm(e['acceptedAnswer']['text'])) for e in faq[0]['mainEntity']]
            if ld != vis:
                fail(f'FAQPage JSON-LD ({len(ld)}) differs from the visible FAQ ({len(vis)})')
                for i, (a, c) in enumerate(zip(ld, vis)):
                    if a != c: print('     first difference at entry', i + 1, '|', a[0][:50]); break
        if re.fullmatch(r'apps/[^/]+/index[^/]*\.html', rel):   # Smart App Banner (iOS Safari): present, and for this page's game
            ban = re.findall(r'<meta name="apple-itunes-app" content="app-id=(\d+)">', s); link = set(re.findall(r'apps\.apple\.com/app/[^/"]+/id(\d+)', s))
            if len(ban) != 1 or {ban[0]} != link: fail(f'Smart App Banner app-id {ban} does not match the store links {sorted(link)}')
        lm = re.search(r'<html[^>]*lang="([^"]+)"', s)
        print('  FAQ visible %d, FAQPage JSON-LD %s, featureList %s, lang %s' % (len(vis), 'yes' if faq else 'no', feats or 'none', lm.group(1) if lm else '?'))
        for w, pg in ((320, p320), (390, p390)):
            pg.goto('file://' + str(f)); r = pg.evaluate(JS)
            if r['over'] > 0: fail(f'{w} px: scrolls sideways by {r["over"]} px: {r["els"]}')
    b.close()
if sys.argv[1] != '--all' and len(set(counts.values())) > 1: fail(f'FAQ counts differ between languages: {counts}')
upd = re.search(r'Last updated: (\d{4}-\d{2}-\d{2})', (ROOT/'llms.txt').read_text())
new, page = max((last_date(f), str(f.relative_to(ROOT))) for f in ROOT.glob('apps/*/index.html'))
print('llms.txt')
if not upd: fail('no «Last updated: YYYY-MM-DD» line')
elif upd.group(1) < new: fail(f'«Last updated» {upd.group(1)} is older than {page} ({new}): re-check its facts and set the date in the same commit')
print('FAILS:', fails); sys.exit(1 if fails else 0)
