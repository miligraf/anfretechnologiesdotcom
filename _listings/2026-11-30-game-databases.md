# Game-database listings: ready to submit (2026-11-30)

Why: AI assistants cite the databases they trust, not small studio sites. The 11-30 check found Coffee and Olive absent and
"Anfre Technologies" unknown (the search resolves to ANF Technology, Estonia). None of the three games or the studio is
in Wikidata, IGDB or MobyGames (Wikidata searched 11-30: no hits). Each needs an account the owner holds, so nothing here
has been submitted. Facts below come from the App Store lookup (11-30) and the site; nothing beyond what the pages say.

Order: Wikidata first (no review queue, feeds Google's Knowledge Graph and most assistants), then IGDB (Twitch login;
feeds Twitch, Discord, many launchers), then MobyGames (moderated; wants your own screenshots and a cover).

## Shared facts

| | Coffee Farm Sim: Tycoon | Vineyard Sim: Wine Tycoon | Olive Farm Sim: Oil Tycoon |
|---|---|---|---|
| App Store ID | 6760603696 | 6760923837 | 6777821576 |
| Released (US) | 2026-03-20 | 2026-04-28 | 2026-08-04 |
| Age rating | 4+ | 12+ | 4+ |
| Site | anfretechnologies.com/apps/coffee-grower-sim/ | …/apps/vineyard-sim/ | …/apps/olive-grove-sim/ |
| Also known as | Coffee Grower Sim | Vineyard Sim | Olive Farm Sim |

All three: iPhone and iPad (iOS 15+), single-player, free with optional one-time in-app purchases, no ads, offline,
10 languages (en, de, es, fr, it, pt, hi, ja, ko, zh-Hans). Developer and publisher: Anfre Technologies LLC (founded 2026,
https://anfretechnologies.com/, App Store developer id 1885264373).

## 1. Wikidata (wikidata.org › log in › «Create a new Item»)

Create the studio first so the games can point to it. Cite the App Store page or the site as the reference on each
statement (property «reference URL», P854).

**Studio** — label `Anfre Technologies LLC`, alias `Anfre Technologies`, description `independent video game developer`.
- instance of (P31): video game developer (Q210167)
- inception (P571): 2026
- official website (P856): https://anfretechnologies.com/
- industry (P452): video game industry (search the label; add if found)

**Each game** — label = store name, alias = «also known as», description `2026 farming simulation video game`.
- instance of (P31): video game (Q7889)
- genre (P136): simulation video game (Q1610017); business simulation game (Q1198141); farming simulation game (Q111149309)
- platform (P400): iOS (Q48493)
- developer (P178) and publisher (P123): the studio item
- publication date (P577): the release date above
- game mode (P404): single-player video game (Q208850)
- distribution format (P437): digital distribution (Q269415)
- App Store app ID (P3861): the id above
- official website (P856): the site page above
- language of work or name (P407): the ten languages (optional)

## 2. IGDB (igdb.com › log in with Twitch › Add game)

Per game: name, alternative name, summary (below), first release date, platform iOS, genres Simulator + Strategy,
theme Business (and Sandbox: no), game mode Single player, developer + publisher Anfre Technologies LLC (create the
company: founded 2026, website), websites (official site page, App Store URL), cover (the app icon at 1024 px) and
3–5 screenshots from the current version.

- **Coffee** — A cozy coffee farming tycoon game for iPhone and iPad. Grow coffee across four origins, pick by ripeness,
  process and dry each lot, score it at the cupping table and climb from the local buyer to direct trade. Free, no ads,
  playable offline.
- **Vineyard** — A cozy winemaking and vineyard tycoon game for iPhone and iPad about patience: grow the grapes, time the
  harvest, ferment and age the wine, and decide which bottles to sell now and which to hold. Free, no ads, playable offline.
- **Olive** — A cozy, decision-driven olive farming and olive oil tycoon game for iPhone and iPad. Tend groves in four
  Mediterranean regions, time the harvest, choose the mill and filtration, and chase Grand Cru extra virgin olive oil.
  Free, no ads, playable offline.

## 3. MobyGames (mobygames.com › sign up › Contribute › Add a game)

Same summaries and facts. MobyGames moderates: it wants a cover image, screenshots you captured yourself, and credits
(the people who made the game: your call what to list). Submit one game first and see how review goes.

## After submitting

Add the new Wikidata item ids and IGDB slugs to the site's JSON-LD `sameAs` lists (each app page and the About page's
Organization) and to `llms.txt`, then run `_tools/sitemap_lastmod.py` and `_tools/indexnow.py`.
