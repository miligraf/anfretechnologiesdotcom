# French (`fr`): term list for the game pages

French (France), standard. Pages: `apps/{vineyard-sim,olive-grove-sim,coffee-grower-sim}/index.fr.html`. Built 2026-12-11 from the pages as they stand after today's triage (authority), the games' `app_fr.arb` and `triage/2026-12-11/site-fr.md`. Every row below was found by grep on the current pages.

- **Address:** *vous* everywhere, imperative in *-ez* ("Choisissez", "Taillez", "écrivez-nous"). The Vineyard and Coffee games say *tu* in-app: take their nouns, never their *tu*.
- **Headings:** sentence case (owner, 2026-12-11): "Les domaines", "Le millésime", "Cultiver & soigner", "Gravir l'échelle". In-game names keep their capitals (Vitrine des Médailles, Origine Protégée, Grand Cycle). Act headings keep "&".
- **Quotation marks:** « » around a name quoted as such (« Lire la frange », « Premier millésime »).
- **Spacing (settled 2026-12-11):** narrow no-break space U+202F before `;` `!` `?` and inside « », no-break space U+00A0 before `:`, everywhere in the text (title, meta, visible text, JSON-LD). In the HTML they are written as entities (`&#8239;`, `&nbsp;`), in the JSON-LD as the characters themselves (JSON has no entities), so the JSON-LD FAQ stays character-for-character identical to the visible FAQ. Still an ordinary space before `%` ("10 %", "0,8 %"). Other no-break spaces: `App&nbsp;Store`, `Grand&nbsp;Cru` (Olive), around the "·" of Coffee's kicker. Em dash with spaces " — " for asides; en dash with spaces in Coffee region names ("Brésil – Cerrado"); decimal comma.
- **Store:** "l'App Store". Button "Télécharger sur l'App Store"; hero "Sur l'App&nbsp;Store sous le nom *Vineyard Sim: Wine Tycoon*."
- **Game names** stay in Latin script exactly as on the English page, colon with no space before it: Vineyard Sim: Wine Tycoon, Olive Farm Sim: Oil Tycoon, Coffee Farm Sim: Tycoon (short: Vineyard Sim, Olive Farm Sim, Coffee Farm Sim). Also untranslated: Estate Bundle, Vintner's Patron, Game Center, iPhone Duo, Olio Nuovo, grape and olive varieties.

Game: V = Vineyard, O = Olive, C = Coffee, all = the three pages.

| English | Français | Game | Note |
|---|---|---|---|
| Full Arc / Endless / Quick | Arc complet / Sans fin / Rapide | V | in-game campaign names; 20 / 5 *millésimes* |
| Full Arc / Endless / Quick Harvest | Grand arc / Sans fin / Récolte éclair | O | in-game; 20 / 5 *ans* |
| Full Arc / Endless / Quick | Grand Cycle / Infini / Rapide | C | in-game, capital C; "en mode Infini" |
| campaign / game / played season by season | campagne / partie / saison par saison | all | "Combien de temps dure une partie ?" |
| Read the rim | Lire le bord | V | in-game button `rimReadAction`; FAQ « Lire le bord », Act II "lire le bord" (settled 2026-12-11) |
| the rim's color / a bright edge / finest season | la couleur du bord / un bord brillant / meilleure saison | V | game and store wording |
| Estate Projects | Projets du domaine | V | in-game; "un seul achat pour le domaine par an" (decided today) |
| Bottling Line / Permanent Crew / Guest House | Ligne de mise en bouteille / Équipe permanente / Maison d'hôtes | V | capitals as on the page |
| Contracts: quality, volume, a buyer, Aged Wine | Contrats / qualité / volume / vin vieilli | V | lowercase in lists; in-game titles "Contrat de volume", "Contrat de vin vieilli" |
| Wine Quality Contract | contrat de qualité | V | in-game "Contrat de qualité" |
| The Vintage Report | Le Rapport de millésime | V | in-game |
| A grower's lot / bought wine | le lot d'un vigneron / le vin du lot | V | in-game title; "le vin du lot" decided today |
| the vertical / three vintages running | la verticale / trois millésimes à la suite | V | in-game |
| Drip Irrigation / Weather Station / Barrel Program / Tasting Room | Irrigation goutte-à-goutte / Station météo / Programme de barriques / Salle de dégustation | V | in-game upgrade names |
| upgrades | améliorations | all | in-game |
| The Competition / Medal Case | Concours / Vitrine des Médailles | V | in-game, capitals kept |
| Local Wine Shop / International Distributor | Caviste local / Distributeur International | V | in-game |
| Table Wine / Reserve / Grand Cru; Unknown / Prestigious | Vin de table / Réserve / Grand Cru / Inconnu / Prestigieux | V | quality, then reputation tiers |
| stainless steel / oak / concrete egg | cuve inox / barriques de chêne / œuf en béton | V | in-game vessel names |
| cool / warm / wild fermentation | à froid / à chaud / levures indigènes | V | in-game |
| estate / estate slots | domaine / emplacements de domaine | V | O labels "Domaine I" to "Domaine IV" |
| blocks | parcelles | V | in-game |
| cellar / vintage / blending / vessel / grape / harvest | cave / millésime / assemblage / contenant / cépage / vendanges | V | |
| grove / mill | oliveraie / moulin | O | |
| Protected Origin seal | sceau Origine Protégée | O | in-game, capitals kept |
| on years / off years | années pleines / année creuse | O | in-game since 1.4.4 (was années de charge / année de repos) |
| thinning the fruit smooths the swing | éclaircir les fruits lisse le cycle | O | in-game sentence |
| Lampante / Virgin / Extra Virgin / Premium EVOO / Grand Cru EVOO | Lampante / Vierge / Vierge extra / HOVE premium / Grand Cru HOVE | O | grades, in-game |
| stone mill / centrifuge / hydraulic press / paper / natural settling | moulin à pierre / centrifugeuse / presse hydraulique / filtration sur papier / décantation naturelle | O | in-game "Moulin à pierre" (`millingNameStone`); not "meule de pierre", "moulin en pierre" |
| buyer channels | circuits de vente | O | decided today |
| bulk truck / gourmet retailers / premium chefs | acheteur en gros / épiceries fines / grands chefs | O | in-game "Acheteur en gros"; game's chef is "Chef étoilé" |
| DOP Estate / supply contracts | Domaine DOP / contrats d'approvisionnement | O | in-game |
| the oil tasting | la dégustation de l'huile | O | |
| Pick by Feel | Cueillette à la main | C | decided today |
| Picking Board | écran de cueillette | C | no name in the game |
| cupping table | table de cupping | C | in-game |
| buyer ladder | échelle des acheteurs | C | in-game; heading "Gravir l'échelle" |
| Local Buyer / Growers Cooperative | Acheteur local / Coopérative de producteurs | C | in-game |
| Specialty Exporter / Direct Trade Roaster | Exportateur de spécialité / Torréfacteur en commerce direct | C | in-game; "direct trade" = commerce direct |
| washed / natural / honey | lavé / naturel / honey | C | in-game "Naturel" (`processing_natural_name`) |
| process (act heading, tag) | Traiter / Traitement | C | in-game "traitement"; heading "Traiter, sécher & déguster" |
| farm | ferme | C | in-game; not "exploitation" |
| patio / raised bed / mechanical dryer | patio / lit surélevé / séchoir mécanique | C | in-game |
| world price / year summary | prix mondial / bilan de l'année | C | featureList "bilan annuel" |
| Specialty / Outstanding | Spécialité / Exceptionnel | C | grades, in-game |
| retire (from a farm) | retirer d'une ferme / retraite | C | in-game "Se retirer", "Retraite" |
| All Regions Bundle / farm slots | Pack toutes régions / emplacements de ferme | C | in-game |
| lot / buyers / reputation | lot / acheteurs / réputation | all | |
| achievements / legacy titles | succès / titres d'héritage | all | "Paramètres › Succès" |
| in-app purchases / Family Sharing | achats intégrés / Partage familial | all | Apple's French terms; optional purchases are "optionnels" |
| Free w/ IAP (hero badge) | Gratuit avec achats intégrés | V, C | |
| Game Center achievements | succès Game Center | all | |
| the core game (offline answer) | le jeu principal | all | |
| cozy | cosy | all | live fr-FR store wording |
| No ads | Sans publicité | all | Olive's badge "No ads, ever": "Jamais de publicité" |
| no account / playable offline | sans compte / jouable hors ligne | all | |
| single-player game, no timers | jeu solo / sans minuteur | O | |
| two-pane layout | deux volets | all | V and C also "mise en page à deux volets" |
| Mendoza, Marlborough, Napa Valley, Tuscany | Mendoza · Argentine / Marlborough · Nouvelle-Zélande / Napa Valley · États-Unis / Toscane · Italie | V | |
| Andalusia, Kalamata, Tuscany, Tunisia | Andalousie / Kalamata / Toscane / Tunisie | O | |
| Brazil Cerrado, Colombia Andean, Ethiopia Highlands, Vietnam Central Highlands | Brésil – Cerrado / Colombie – Andes / Éthiopie – Hauts Plateaux / Vietnam – Hauts Plateaux du Centre | C | decided today |
| Free to download / One-time purchases (hero badges) | Téléchargement gratuit / Achats uniques | V, O, C | 2026-12-13; replace the badge "Gratuit avec achats intégrés" (V, C); O has only the first |
| core gameplay works offline, with no internet connection | le jeu principal fonctionne hors ligne, sans connexion internet | all + compare | 2026-12-13, one wording on every page (planner); FAQ: "Le jeu principal de X fonctionne hors ligne sur iPhone et iPad, sans connexion internet" |
| Buying or restoring an in-app purchase needs a connection. | Acheter ou restaurer un achat intégré nécessite une connexion. | all + compare | 2026-12-13, one wording |
| Free / In-app purchase (grove eyebrow) | Gratuit / Achat intégré | O | 2026-12-13 |
| Estate Patron / Roaster's Patron (supporter packs) | le pack Estate Patron / le pack Roaster's Patron | O, C | 2026-12-13, English names kept (planner); in-game `settingsPatronTitle` "Mécène du Domaine" (O), "Mécène du Torréfacteur" (C) **Superseded 2026-12-13 (planner, after all nine translators asked): the pages use the name the game shows in this language (`settingsPatronTitle` in the app's ARB): Olive pack Mécène du Domaine, Coffee pack Mécène du Torréfacteur.** |
| Compare the three games (footer link, eyebrow) | Comparer les trois jeux | all + compare | 2026-12-13 |
| games without ads / farming and tycoon games | jeux sans pub / jeux de ferme et de gestion | compare | 2026-12-13; "sans pub" in title, h1, tag and first FAQ (the typed phrase), "sans publicité" in running text |
| a supporter pack (generic) | un pack de soutien | compare | 2026-12-13 |
| five invented estates (Vintage Report) | cinq domaines fictifs | V | 2026-12-13 |
| Work / Purpose (masthead nav) | Nos jeux / Notre mission | compare | 2026-12-13 triage; Purpose links to the home's business-purpose section, not "Notre approche" |

## Decided today (2026-12-11)

- Sentence case in headings (owner); "Première pression", not "Première Pressée".
- "Cueillette à la main" for Pick by Feel; Coffee region names in French with " – " (English had been left on the page).
- Olive: "circuits de vente", "acheteur en gros" (the player sells; "circuits d'achat" said buying).
- Vineyard: "un seul achat pour le domaine par an" ("achat du domaine" read as buying the estate); "Ou laissez passer l'offre", "le vin du lot".
- All three: "Vous jouez sans identifiant, sans inscription et sans compte"; "l'adresse e-mail"; button "Télécharger sur l'App Store".
- "La réputation vous ouvre les portes des meilleurs acheteurs" (V, C; "ouvre les acheteurs" was a calque); "cosy" for cozy (live store text); fermentations with the game's names; Coffee "retraite", not "retrait".

- Term settling (2026-12-11, `triage/2026-12-11/terms-settle-fr-de-hi.md`): "Lire le bord" (the game's dominant form); "naturel", "moulin à pierre", "ferme" (C) as the games say; badge "Gratuit avec achats intégrés"; "optionnels", "le jeu principal", "succès Game Center" (the forms used most); Olive nav "L'année", Coffee kicker "Dépêche de terrain № 01", Coffee act heading "Traiter, sécher & déguster"; "&" kept in act headings (all three pages and the English use it); no-break spaces added on the three pages.

## Inconsistent, to settle

- **Game, next version: Read the rim (V):** the page now says "Lire le bord" like the game's button, legend and achievement title; the one stray game string is `achievement_rim_edge_description` "Lis la frange d'un vin dans sa meilleure saison." → "Lis le bord d'un vin dans sa meilleure saison."
- **Game, next version: Campaign names differ by game:** Full Arc is Arc complet (V `campaign_full_name`), Grand arc (O `campaignFullTitle`), Grand Cycle (C `campaignModeFullName`, `achievement_full_arc_complete_title`); Endless is "Sans fin" (V, O) but "Infini" (C `campaignModeEndlessName`). Proposed: "Arc complet" and "Sans fin" in all three games (O's "Récolte éclair" is right: the English is "Quick Harvest"). Each page follows its own game until then.
