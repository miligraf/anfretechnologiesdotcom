# Measurement contract: `store_click`

This documents the provider-neutral click hook wired into every page with an
App Store CTA. It is a contract for what actually fires today — not a spec
for what could be added later.

## Where it lives

Each page (`index.html` at the site root, `/about/index.html`, `/press/index.html`,
`/games-without-ads/index*.html` and each `apps/<app>/index*.html`, including
localized variants) ends with an inline
script that adds one document-level click listener:

```js
document.addEventListener("click", function (event) {
  var trigger = event.target.closest && event.target.closest("[data-app][data-placement]");
  if (!trigger) return;
  var detail = { app: trigger.getAttribute("data-app"), placement: trigger.getAttribute("data-placement") };
  document.dispatchEvent(new CustomEvent("store_click", { detail: detail }));
  if (typeof window.gtag === "function") {
    window.gtag("event", "store_click", { app: detail.app, placement: detail.placement });
  }
});
```

The listener is delegated on `document`, so it fires for any click that
bubbles up through an element matching `[data-app][data-placement]` —
in practice, the App Store CTA anchors.

## When it fires

On any click on an element carrying both `data-app` and `data-placement`
attributes (or a click on a descendant of such an element, e.g. an icon or
span inside the CTA link). It does not fire on hover, focus, or keyboard
activation that doesn't dispatch a `click` event.

## Event: `store_click`

A `CustomEvent` named `store_click`, dispatched on `document`. Any script on
the page can listen for it:

```js
document.addEventListener("store_click", function (e) {
  console.log(e.detail.app, e.detail.placement);
});
```

### `detail` fields (as implemented)

| Field | Source | Meaning |
|---|---|---|
| `app` | `data-app` attribute on the clicked trigger | Which app the CTA points to, e.g. `coffee-grower-sim`, `vineyard-sim`, `olive-farm-sim` |
| `placement` | `data-placement` attribute on the clicked trigger | Where on the page the CTA lives, e.g. `home-card` (portfolio card on the root `index.html`) or `app-hero` (hero CTA on an app's own page) |

No other fields (`source`, `campaign`, `locale`, `href`) are present in the
event detail. If future work adds them, update this table to match — don't
assume they exist because they'd be useful.

## Trigger attributes

CTA anchors carry both attributes so the delegated listener above can find
them:

- `data-app="<app-slug>"` — which app.
- `data-placement="<placement-slug>"` — which spot on the page. Current
  values in use: `home-card`, `app-hero`, `press-card` and `compare-table`. The three App Store
  CTAs on `/press/` use `press-card`; the three on `/games-without-ads/` (ten languages, since
  2026-12-13) use `compare-table`, with `ct=compare-<game>` and `ct=compare-<game>-<loc>`.
  Since 2026-12-26 the English `/games-without-ads/` page also has `game-choice` (the cards above
  the table) and `closing-choice` (the last block); those six links carry the same
  `ct=compare-<game>` as the table. `/about/` has `about-card` with its own `ct=about-<game>`.
  The game pages have, besides `app-hero`: `app-gameplay` (after the gameplay section),
  `app-regions` (after the regions) and `app-closing` (the block after the FAQ). All four
  carry the page's one `ct=app-<game>-hero`, so only `placement` in GA4 tells them apart.
  Vineyard's guide pages (since 2026-12-27) have one button each, `guide-closing`, with `ct=guide-vineyard[-<loc>]`,
  `ct=aging-vineyard[-<loc>]` (`sell-or-age`) and `ct=glossary-vineyard[-<loc>]`.
  The guide pages of the games (since 2026-12-27) have one store link each, at the end:
  `guide-closing`, with a `ct` of its own per page and language, for Olive `ct=guide-olive`,
  `ct=oil-grades-olive` and `ct=glossary-olive`, then `-<loc>`. They carry the Smart App Banner too.

- Guide pages of Coffee Farm Sim (2026-12-27, `guide*.html`, `specialty-coffee*.html`, `glossary*.html` in
  `apps/coffee-grower-sim/`): one App Store button each, placements `guide-closing`, `specialty-coffee-closing` and
  `glossary-closing`, with `ct=guide-coffee` (English) and `ct=guide-coffee-<loc>`. They carry the Smart App Banner tag too.

## Google Analytics (GA4) forwarding

Every page loads GA4 (`G-J2K53RGQPB`, the site's own property, separate from the
apps' Firebase property) in `<head>`. On each CTA click the listener also calls:

```js
gtag("event", "store_click", { app: detail.app, placement: detail.placement });
```

`app` and `placement` arrive in GA4 as event parameters; register them as
event-scoped custom dimensions in the property to report on them. Page views
come from the standard `gtag("config", …)` call.

## Apple `ct` campaign token

Separately from the JS hook, each App Store link's `href` carries a `ct`
query parameter, e.g. `ct=home-coffee` or `ct=app-vineyard-hero-de`. This
is Apple's own campaign-attribution token, read by App Store Connect/App
Analytics on the App Store side after the user lands there — it is not read
or set by the `store_click` JS and doesn't appear in the event `detail`. It
lets App Store analytics distinguish which on-site link a store visit came
from (home card vs. app-page hero, and per-locale page for localized
variants).

Current Vineyard Sim localized hero campaigns:

- `/apps/vineyard-sim/index.ja.html` → `app-vineyard-hero-ja`
- `/apps/vineyard-sim/index.ko.html` → `app-vineyard-hero-ko`
- `/apps/vineyard-sim/index.zh-Hans.html` → `app-vineyard-hero-zh-hans`
- `/apps/vineyard-sim/index.hi.html` → `app-vineyard-hero-hi`

All four retain `data-app="vineyard-sim"` and `data-placement="app-hero"`;
the locale distinction is in Apple's `ct` token, not the provider-neutral
event detail.

## Smart App Banner (2026-12-08)

Each game page (`apps/*/index*.html`, 30 pages) carries
`<meta name="apple-itunes-app" content="app-id=…">`. iOS Safari shows Apple's
own banner at the top of the page ("View" / "Open"); other browsers and
in-app browsers ignore the tag. A tap on it is **not** a `store_click`: the
banner is Safari's, not the page's, so no script sees it. From this date the
GA4 `store_click` count is a floor for store visits from phones, not the
total. The home page has three games and no banner.

## Apple `pt` provider token (2026-12-08)

Apple's help says a campaign needs both a provider token and a campaign
token. The studio's provider token is **`pt=128630411`**, read on 2026-12-08
from App Store Connect › Analytics › Campaigns › Generate a Campaign Link.
All App Store links that carry a `ct` now have the generator's
form: `?pt=128630411&ct=<campaign>&mt=8` (written `&amp;` inside HTML
attributes, plain `&` in JSON-LD and `llms.txt`). A new store link needs all
three. The JSON-LD `sameAs` links and the developer-page links stay bare: they
identify the game or the studio and carry no campaign.

App Analytics lists a campaign only once at least 5 Apple Accounts have
installed the app through it. Before this change Vineyard's Campaigns page
had no data (90 days to 2026-12-07).
