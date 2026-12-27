#!/usr/bin/env python3
"""Site check for one app folder or the whole site. Read-only (except --stamp, below). Needs Playwright (on this Mac: Hermes' venv).
  ~/.hermes/hermes-agent/venv/bin/python _tools/check_site.py vineyard-sim      # one app's pages (all but the privacy pages)
  ~/.hermes/hermes-agent/venv/bin/python _tools/check_site.py --all             # every page in the sitemap, plus 404, privacy, terms and the games' privacy pages
Run before committing a site change (with sitemap_lastmod.py). Written 2026-12-02, when 25 of 33 pages scrolled sideways at 320 px
and the localized pages had four FAQ entries against the English seven.
Checks per page: JSON-LD parses; FAQPage JSON-LD (if present) says exactly what the visible FAQ says; FAQ count;
sideways scroll at 320 and 390 px with every <details> open (prints the elements that stick out); on a game page or guide, the Smart App
Banner tag carries the app id of the page's store links. Once per run: llms.txt's «Last updated» is not older than the newest
English game page (its last commit, or today if uncommitted), the rule the portfolio's studio_site_health.py applies after the push;
and each game's llms.txt entry names the same «N Game Center achievements» as that game's English page (added 2026-12-26: a rewrite
of llms.txt dropped the three counts and only the health check, which reads the live site, could see it; the count against the app's
own catalogue stays in the health check).
Translation sync (added 2026-12-11, translation_sync.py, state in _tools/translation_sync.json): for each game's index, privacy and
(since 2026-12-27) guide pages, every translation is stamped against the English page's text; when the English text changes, each stamped translation FAILs
(«English changed since <loc> was synced on <date>», with the English segments that are new or changed) until it is stamped again.
A translation never stamped is a WARN, not a FAIL. One summary line per app when everything stamped is in sync.
  ~/.hermes/hermes-agent/venv/bin/python _tools/check_site.py --stamp vineyard-sim|--all [--page index|privacy|<guide>] [--loc es,fr,...]
records the English page's current text for those translations (default: all its translated pages, all nine languages).
STAMP ONLY AFTER the translations were brought in line with the English page and the whole localized page was re-read.
Exit 1 if any FAIL line was printed."""
import html, json, os, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.dont_write_bytecode = True
from sitemap_lastmod import last_date
import translation_sync
ROOT = Path(__file__).resolve().parent.parent
STAMP_HELP = """usage: check_site.py --stamp <app>|--all [--page index|privacy|<guide>] [--loc de,es,fr,it,pt,ja,ko,zh-Hans,hi]
Records the English page's current text as the version these translations match, with today's date (default: all its
translated pages, all nine languages), in _tools/translation_sync.json. A later change to the English text makes check_site.py FAIL them again.
STAMP ONLY AFTER the translations were brought in line with the English page and the whole localized page was re-read."""
if len(sys.argv) < 2 or sys.argv[1] in ('-h', '--help'):
    print(__doc__); sys.exit(0 if len(sys.argv) > 1 else 2)
if sys.argv[1] == '--stamp':
    a = sys.argv[2:]
    if '-h' in a or '--help' in a: print(STAMP_HELP); sys.exit(0)
    opts = dict(zip(a[1::2], a[2::2]))
    apps = translation_sync.apps(ROOT) if a[:1] == ['--all'] else a[:1]
    if (not apps or apps[0].startswith('-') or len(a) % 2 == 0 or set(opts) - {'--page', '--loc'}
            or set(opts.get('--loc', 'de').split(',')) - set(translation_sync.LOCS)
            or not all((ROOT/'apps'/x/'index.html').is_file() for x in apps)
            or not all(opts.get('--page', 'index') in translation_sync.pages_of(ROOT, x) for x in apps)):
        print(STAMP_HELP); sys.exit(2)
    pg = [opts['--page']] if '--page' in opts else None
    lc = opts['--loc'].split(',') if '--loc' in opts else None
    for line in translation_sync.stamp(ROOT, apps, pg, lc): print(line)
    sys.exit(0)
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
    return sorted(f for f in (ROOT/'apps'/arg).glob('*.html') if not f.name.startswith('privacy'))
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
        if re.fullmatch(r'apps/[^/]+/(?!privacy)[^/]+\.html', rel):   # Smart App Banner (iOS Safari): present, and for this page's game
            ban = re.findall(r'<meta name="apple-itunes-app" content="app-id=(\d+)">', s); link = set(re.findall(r'apps\.apple\.com/app/[^/"]+/id(\d+)', s))
            if len(ban) != 1 or {ban[0]} != link: fail(f'Smart App Banner app-id {ban} does not match the store links {sorted(link)}')
        lm = re.search(r'<html[^>]*lang="([^"]+)"', s)
        print('  FAQ visible %d, FAQPage JSON-LD %s, featureList %s, lang %s' % (len(vis), 'yes' if faq else 'no', feats or 'none', lm.group(1) if lm else '?'))
        for w, pg in ((320, p320), (390, p390)):
            pg.goto('file://' + str(f)); r = pg.evaluate(JS)
            if r['over'] > 0: fail(f'{w} px: scrolls sideways by {r["over"]} px: {r["els"]}')
    b.close()
if sys.argv[1] != '--all':
    by_page = {}
    for rel, n in counts.items(): by_page.setdefault(Path(rel).name.split('.')[0], {})[rel] = n
    for page, c in by_page.items():
        if len(set(c.values())) > 1: fail(f'{page}: FAQ counts differ between languages: {c}')
print('translation sync')
for level, line in translation_sync.check(ROOT, translation_sync.apps(ROOT) if sys.argv[1] == '--all' else [sys.argv[1]]):
    if level == 'FAIL': fail(line)
    else: print('  ' + (level + ' ' if level else '') + line)
llms = (ROOT/'llms.txt').read_text()
upd = re.search(r'Last updated: (\d{4}-\d{2}-\d{2})', llms)
new, page = max((last_date(f), str(f.relative_to(ROOT))) for f in ROOT.glob('apps/*/index.html'))
print('llms.txt')
if not upd: fail('no «Last updated: YYYY-MM-DD» line')
elif upd.group(1) < new: fail(f'«Last updated» {upd.group(1)} is older than {page} ({new}): re-check its facts and set the date in the same commit')
ACH = r'(\d+) Game Center achievements'
for f in sorted(ROOT.glob('apps/*/index.html')):   # every game, whatever the argument: llms.txt is one file for the whole site
    slug = f.parent.name
    on_page = sorted({int(n) for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', f.read_text(), re.S) for n in re.findall(ACH, m)})
    entry = re.search(r'^- \[[^\]]+\]\(https://anfretechnologies\.com/apps/' + re.escape(slug) + r'/\).*$', llms, re.M)
    in_llms = sorted({int(n) for n in re.findall(ACH, entry.group(0))}) if entry else []
    if not entry: fail(f'{slug}: no entry in llms.txt')
    elif len(on_page) != 1: fail(f'{slug}: the English page\'s JSON-LD names {on_page or "no"} «N Game Center achievements»; it must name one count')
    elif in_llms != on_page: fail(f'{slug}: llms.txt entry says {in_llms or "no"} «N Game Center achievements», the English page says {on_page[0]}')
    else: print(f'  {slug}: {on_page[0]} Game Center achievements on the page and in llms.txt')
print('FAILS:', fails); sys.exit(1 if fails else 0)
