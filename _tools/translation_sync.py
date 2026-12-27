#!/usr/bin/env python3
"""Translation sync for the game pages, used by check_site.py (the check and its --stamp mode). Stdlib only.

Each localized page (apps/<app>/<page>.<loc>.html) is stamped against a snapshot of its English page (<page>.html):
the hashes of every segment a translator must carry over (title, meta description, og:/twitter: title, description and
image alt, visible body text and image alt text, JSON-LD description, FAQ questions and answers, featureList items).
When the English page's segments no longer match a locale's snapshot, check_site.py FAILs that locale until someone
brings the translation in line and stamps it again.

STAMP ONLY AFTER the translations were brought in line with the English page and the whole localized page was re-read.

State: _tools/translation_sync.json (the folder starts with «_», so GitHub Pages does not publish it).
Written 2026-12-11, after the 2026-11-30 English titles, descriptions and badges reached none of the nine languages.
"""
import datetime as dt, hashlib, html, json, re
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

LOCS = ['de', 'es', 'fr', 'it', 'pt', 'ja', 'ko', 'zh-Hans', 'hi']
PAGES = ['index', 'privacy']   # every game has these; pages_of() adds a game's other translated pages (guides)
STATE = '_tools/translation_sync.json'
META_TEXT = {'description', 'og:title', 'og:description', 'og:image:alt',
             'twitter:title', 'twitter:description', 'twitter:image:alt'}
INLINE = {'a', 'abbr', 'b', 'bdi', 'bdo', 'cite', 'code', 'em', 'i', 'kbd', 'mark', 'q', 's', 'small', 'strong', 'sub',
          'sup', 'time', 'u', 'wbr'}
SKIP = {'script', 'style', 'noscript', 'template'}


def norm(t):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t))).strip()


def _jsonld(data, out):
    if isinstance(data, list):
        for x in data: _jsonld(x, out)
        return
    if not isinstance(data, dict):
        return
    if data.get('@type') == 'Question':
        out.append(('FAQ question', data.get('name', '')))
        ans = data.get('acceptedAnswer')
        if isinstance(ans, dict): out.append(('FAQ answer', ans.get('text', '')))
        return
    for k, v in data.items():
        if k == 'description' and isinstance(v, str):
            out.append(('JSON-LD description', v))
        elif k == 'featureList':
            for item in (v if isinstance(v, list) else str(v).split(',')): out.append(('featureList', str(item)))
        elif isinstance(v, (dict, list)):
            _jsonld(v, out)


class _Segments(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.buf, self.skip, self.in_head, self.in_title, self.ld = [], [], 0, False, False, None

    def flush(self):
        if self.buf: self.out.append(('body', ''.join(self.buf))); self.buf = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'head': self.in_head = True
        elif tag == 'body': self.in_head = False
        if tag == 'script' and a.get('type') == 'application/ld+json': self.ld = []
        if tag in SKIP: self.skip += 1
        if tag == 'title': self.in_title = True; self.title = []
        elif tag == 'meta':
            key = a.get('name') or a.get('property') or ''
            if key in META_TEXT and a.get('content'): self.out.append((key, a['content']))
        if tag not in INLINE and not self.in_head: self.flush()
        if tag == 'img' and a.get('alt') and not self.in_head: self.out.append(('image alt', a['alt']))

    def handle_endtag(self, tag):
        if tag == 'head': self.in_head = False
        if tag in SKIP: self.skip = max(0, self.skip - 1)
        if tag == 'script' and self.ld is not None:
            try: _jsonld(json.loads(''.join(self.ld)), self.out)
            except ValueError: pass   # check_site.py FAILs JSON-LD that does not parse
            self.ld = None
        if tag == 'title' and self.in_title: self.in_title = False; self.out.append(('title', ''.join(self.title)))
        if tag not in INLINE and not self.in_head: self.flush()

    def handle_data(self, d):
        if self.ld is not None: self.ld.append(d)
        elif self.in_title: self.title.append(d)
        elif not self.skip and not self.in_head: self.buf.append(d)


def segments(text):
    """[(kind, normalised text)] in document order: what a translator must carry over from this page."""
    p = _Segments(); p.feed(text); p.close(); p.flush()
    return [(k, n) for k, t in p.out if (n := norm(t)) and any(c.isalnum() for c in n)]


def seg_hash(kind, text):
    return hashlib.sha256(f'{kind}\t{text}'.encode()).hexdigest()[:16]


def snapshot_id(hashes):
    return hashlib.sha256('\n'.join(hashes).encode()).hexdigest()[:12]


def load(root):
    f = Path(root) / STATE
    return json.loads(f.read_text()) if f.exists() else {'snapshots': {}, 'pages': {}}


def save(root, state):
    used = {s['snapshot'] for locs in state['pages'].values() for s in locs.values()}
    state['snapshots'] = {k: v for k, v in state['snapshots'].items() if k in used}
    (Path(root) / STATE).write_text(json.dumps(state, indent=1, sort_keys=True, ensure_ascii=False) + '\n')


def apps(root):
    return sorted(d.name for d in (Path(root) / 'apps').iterdir() if (d / 'index.html').is_file())


def pages_of(root, app):
    """PAGES, then the game's other pages that have a translation (guide.html with guide.de.html …), by name."""
    d = Path(root) / 'apps' / app
    more = {f.name[:-len(f'.{l}.html')] for l in LOCS for f in d.glob(f'*.{l}.html')}
    return PAGES + sorted(p for p in more - set(PAGES) if (d / f'{p}.html').is_file())


def english(root, app, page):
    f = Path(root) / 'apps' / app / f'{page}.html'
    return segments(f.read_text()) if f.is_file() else None


def localized(root, app, page):
    return [l for l in LOCS if (Path(root) / 'apps' / app / f'{page}.{l}.html').is_file()]


def short(t, n=72):
    return t if len(t) <= n else t[:n - 1] + '…'


def check(root, app_list):
    """[(level, line)], level 'FAIL', 'WARN' or '' (info). One info line per app when every stamped page is in sync."""
    state, out = load(root), []
    for app in app_list:
        ok, rows = [], []
        for page in pages_of(root, app):
            segs = english(root, app, page); locs = localized(root, app, page)
            if segs is None or not locs: continue
            cur = [seg_hash(k, t) for k, t in segs]
            stamps = state['pages'].get(f'{app}/{page}', {})
            never = [l for l in locs if l not in stamps]
            if never: rows.append(('WARN', f'{app}/{page}: never synced with the English page: {", ".join(never)}'))
            groups = {}
            for l in locs:
                if l in stamps: groups.setdefault((stamps[l]['snapshot'], stamps[l]['stamped']), []).append(l)
            synced = []
            for (sid, date), ls in sorted(groups.items(), key=lambda g: g[0][1]):
                snap = state['snapshots'].get(sid)
                if snap == cur: synced += ls; continue
                for l in ls:
                    why = f'English changed since {l} was synced on {date}' if snap is not None else f'snapshot {sid} of {l} is missing from {STATE}'
                    rows.append(('FAIL', f'{app}/{page}.{l}.html: {why}'))
                if snap is None: continue
                left = Counter(snap); new = []
                for (k, t), h in zip(segs, cur):
                    if left[h] > 0: left[h] -= 1
                    else: new.append(f'{k}: {short(t)}')
                rows.append(('', f'   English segments new or changed: {len(new)}, removed: {sum(left.values())}'
                                 f' (since {date}, {", ".join(ls)})'))
                rows += [('', '     ' + s) for s in new[:8]]
                if len(new) > 8: rows.append(('', f'     … and {len(new) - 8} more'))
            if synced:
                dates = sorted({stamps[l]['stamped'] for l in synced})
                ok.append(f'{page} {len(synced)}/{len(locs)} in sync (stamped {", ".join(dates)})')
        if ok: out.append(('', f'{app}: ' + '; '.join(ok)))
        out += rows
    return out


def stamp(root, app_list, pages=None, locs=None, today=None):
    """Record the English page's current snapshot for these locales. Returns the lines to print."""
    state, out, today = load(root), [], today or dt.date.today().isoformat()
    for app in app_list:
        for page in pages or pages_of(root, app):
            segs = english(root, app, page)
            if segs is None: out.append(f'{app}/{page}: no English page, nothing stamped'); continue
            have = localized(root, app, page)
            todo = [l for l in (locs or LOCS) if l in have]
            missing = [l for l in (locs or LOCS) if l not in have]
            if not todo: out.append(f'{app}/{page}: no localized pages for {", ".join(missing)}'); continue
            cur = [seg_hash(k, t) for k, t in segs]; sid = snapshot_id(cur)
            state['snapshots'][sid] = cur
            entry = state['pages'].setdefault(f'{app}/{page}', {})
            for l in todo: entry[l] = {'snapshot': sid, 'stamped': today}
            out.append(f'stamped {app}/{page} {today}: {", ".join(todo)} (snapshot {sid}, {len(cur)} English segments)'
                       + (f'; no page for {", ".join(missing)}' if missing else ''))
    save(root, state)
    return out
