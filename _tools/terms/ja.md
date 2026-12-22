# Term list: Japanese (`ja`)

Pages: `apps/vineyard-sim/index.ja.html` (V), `apps/olive-grove-sim/index.ja.html` (O), `apps/coffee-grower-sim/index.ja.html` (C), as of 2026-12-11 after the second-model review. The pages are the reference; in-app names come from each game's `lib/l10n/app_ja.arb`.

- **Language:** Japanese, standard written. Polite です/ます in FAQ answers, support text and featureList sentences; questions end in ですか？ or とは？. Literary blocks (overture, acts/phases, region notes, pull quote) use plain だ/である style (試練の地, 決断そのものだ). One style per block.
- **Punctuation and spacing:** full-width 、。：？（）「」 (FAQ feature names in 「」). The interpunct ・ joins pairs and compound names (iPhone・iPad, ブラジル・セラード, ナパ・ヴァレー). Dash —— (two U+2014) in Japanese text, FAQ answers and alt text included (はい——…); " — " only after a Latin game name in `<title>`, the meta description and the store aria-label. No space between Latin and kana on any page (Vineyard Simは, App Storeでは, Game Centerの, JavaScriptが).
- **Numbers and units:** Arabic numerals with counters in FAQ and lists (3つ, 20年, 5ヴィンテージ, 10言語, 実績21個, 80点以上, 0.8%, 12+ / 4+); kanji numerals in literary lines (二十ヴィンテージ, 十五年, 四つの地域).
- **Store:** "App Store" stays in Latin. Hero: App Storeでは *game name* として配信(中). CTA: App Storeでダウンロード (C in two lines: App Storeで / ダウンロード); its aria-label App Storeでダウンロード — *game name* on all three. Footer: 無断転載を禁じます. Links to English-only pages end in （英語）. Age rating: 年齢制限は12+です / 4+です. **Names in Latin:** game and store names exactly as on the English page (Vineyard Sim: Wine Tycoon, Olive Farm Sim: Oil Tycoon, Coffee Farm Sim: Tycoon), plus Game Center, iPhone, iPad, iPhone Duo, iOS, EVOO, DOP and the olive variety names (Picual · Arbequina).

| English | 日本語 | Game | Note |
|---|---|---|---|
| Full Arc | フルアーク | V O C | 20ヴィンテージ (V), 20年 (O), 15年 (C) |
| Endless | エンドレス | V O C | hero prose: 終わりのないワイナリー / 終わりのない農園 |
| Quick / Quick Harvest | クイック / クイック収穫 | V O C | クイック収穫 is Olive's own name (app) |
| campaign | キャンペーン | V O C | |
| vintage | ヴィンテージ | V | |
| estate (Vineyard) | ワイナリー | V | エステート only inside エステートバンドル |
| grove (Olive), farm (Coffee) | 農園 | O C | Olive also オリーブ農園 |
| block | 区画 | V | app 区画 |
| cellar | セラー | V | |
| grape | ぶどう | V | hiragana |
| region | 地域 | V O C | 産地 only where English says "origins" (C JSON-LD description) |
| buyer | 買い手 | V O C | the "a buyer" contract is 取引先 (V) |
| reputation | 評判 | V O C | |
| upgrade | アップグレード | V O C | |
| achievements | 実績 | V O C | all three apps; 達成項目 retired |
| legacy title / Legacy (C tag) | 称号 | V O C | no レガシー; the Coffee app says 遺産 / 軌跡 (see the 2026-12-11 settle report) |
| Estate Bundle / All Regions Bundle | エステートバンドル / 全地域バンドル | V O C | 全地域バンドル is Coffee's |
| Vintner's Patron pack | 「ワイナリーのパトロン」パック | V | |
| in-app purchase | アプリ内課金 | V O C | "optional one-time purchase" (O): 任意で買い切り購入 |
| Family Sharing | ファミリー共有 | V O C | Apple's term |
| Read the rim | 縁の色を見る | V | app; 「縁の色を見る」 in the FAQ |
| finest season | 最高の季節 | V | app |
| Estate Projects / Permanent Crew / estate standing | ワイナリー整備 / 常勤スタッフ / 格付け | V | app |
| Volume Contract | 数量 | V | listed as 数量 in the contracts; app 数量契約 |
| Wine Quality Contract | 品質契約 | V | app |
| The Vintage Report | ヴィンテージ・レポート | V | app |
| a grower's lot / bought wine (the lot's) | 生産者のロット / ロットのワイン | V | 生産者のロット is the app title |
| the vertical | バーティカル | V | app |
| Reserve | レゼルヴ | V | app |
| Grand Cru | グラン・クリュ / グランクリュ | V O | V グラン・クリュ, O グランクリュ EVOO: each as its own app |
| Barrel Program | 樽熟成プログラム | V | app |
| The Competition / Medal Case | コンペティション / メダルケース | V | app |
| Concrete Egg | コンクリートエッグ | V | app vessel name |
| the cooper's lot | 樽職人の在庫 | V | app |
| ripening (grapes) / aging (wine) / ripeness (Coffee) | 成熟 / 熟成 / 完熟 | V C | 熟成 only for wine aging; Coffee 完熟 |
| mill | 搾油所 | O | |
| stone mill, centrifuge, hydraulic press; Olio Nuovo, paper, natural settling | 石臼 / 遠心分離 / 油圧プレス / オリオ・ヌオーヴォ / 紙ろ過 / 自然沈降 | O | app; unfiltered = 無ろ過 |
| Protected Origin seal | 原産地保護の証 | O | full form 地域の原産地保護の証 |
| on years / off years | 表年 / 裏年 | O | fruit thinning = 摘果 |
| supply contracts | 供給契約 | O | app |
| DOP Estate | DOPエステート | O | app writes DOP エステート |
| bulk / gourmet retailer / premium chef | バルク業者 / グルメ小売店 / 一流シェフ | O | app buyer names |
| Pick by Feel | 手で実を摘む | C | app `pickByFeelTitle` since 2.6.6 (was 手で枝を摘む); in 「」 in running text, bare in the tag; app bonus line 手摘み |
| haptics | 触覚フィードバック | O C | both apps' settings; 振動 retired |
| picking passes / Picking Board | 摘み取りの回 / 摘み取りボード | C | 摘み取りボード: no app string found |
| buyer ladder | 買い手ランク | C | app `hubLadderTitle` since 2.6.6 (was 買い手のはしご); verb ランクを上げる / 上がる |
| cupping table / Specialty | カッピングテーブル / スペシャルティ | C | 80点以上がスペシャルティ |
| washed / natural / honey | ウォッシュト / ナチュラル / ハニー | C | processing = 精製 |
| patio / raised bed / mechanical dryer | パティオ / アフリカンベッド / 機械乾燥機 | C | app |
| year summary | 年間サマリー | C | app |
| lot | ロット | V O C | |
| Mendoza, Marlborough, Napa Valley, Tuscany | メンドーサ / マールボロ / ナパ・ヴァレー / トスカーナ | V | |
| Andalusia, Kalamata, Tuscany, Tunisia | アンダルシア / カラマタ / トスカーナ / チュニジア | O | |
| Brazil Cerrado, Colombia Andean, Ethiopia Highlands, Vietnam Central Highlands | ブラジル・セラード / コロンビア・アンデス / エチオピア高地 / ベトナム中部高原 | C | app writes ブラジル - セラード |
| Premium (paid region) | プレミアム | V C | |
| forgiving | 失敗を取り返しやすい | V O C | |
| two-pane layout (iPhone Duo) | 2ペインのレイアウト | V O C | O featureList: 2ペイン表示 |
| cozy | くつろぎの | V O C | titles and descriptions |
| no ads | 広告なし | V O C | O badge: 広告は一切なし |
| playable offline | オフラインでプレイ可能 | V O C | featureList |
| core gameplay (offline FAQ, C loop FAQ) | 基本的なゲームプレイ | V O C | はい——基本的なゲームプレイは完全にオフラインで動作し、インターネット接続は不要です。 on all three |
| Free with IAP (badge) | 基本無料（アプリ内課金あり） | V C | |
| no account | アカウント不要 | V O C | |
| single-player, no timers | シングルプレイヤーゲーム / タイマーなし / 飛ばせるタイマーもない | O C | C: 飛ばせるタイマーもない |

## Decided today (triage 2026-12-11)

- 成熟 for grape ripening (熟成 is the cellar mechanic); Coffee ripeness is 完熟. ロットのワイン for "bought wine" (購入したワイン read as buying finished wine).
- 2ペインのレイアウト for two-pane (2画面 = two screens). 失敗を取り返しやすい for "forgiving" on all three pages.
- 称号 without レガシー (the apps have none). Olive: 農園 not 農地; one seal term, 地域の原産地保護の証.
- より良い買い手と取引できるようになり for "reputation opens buyers" (買い手が開き retired); 最高段階 for top tier; ぶどう in hiragana; 奥付 for Colophon.
- Kept because they are in-app: コンクリートエッグ, 最高の季節, はしご (買い手ランク since Coffee 2.6.6), 摘み取りの回, 機械乾燥機. Kept: 無断転載を禁じます (V, O) and （英語） after links to English-only pages (V).

## Settled 2026-12-11 (terms-settle)

- 実績 for achievements (C's 達成項目 replaced); 基本的なゲームプレイ in the offline answer, one sentence on all three; 基本無料（アプリ内課金あり） as the badge; 地域 in C's section tag and aria-label (産地 kept for "origins" in the JSON-LD description); 触覚フィードバック for haptics (O's 振動 replaced); 手で枝を摘む for Pick by Feel (app name; 手で実を摘む since Coffee 2.6.6); 称号 for C's Legacy tag.
- Page chrome: dash ——; no Latin–kana space; store aria-label App Storeでダウンロード; 無断転載を禁じます; （英語） on every link to an English-only page; 年齢制限は…です.

## Added 2026-12-13 (copy batch and the comparison page)

- **Offline, one wording everywhere (replaces the 12-11 answer above):** "core gameplay works offline, with no internet connection" = 基本的なゲームプレイはオフラインで動作し、インターネット接続は不要です (FAQ answers insert 、iPhoneでもiPadでも after は). "Buying or restoring an in-app purchase needs a connection." = アプリ内課金の購入や復元には、インターネット接続が必要です。 完全に dropped with the English "fully". The FAQ answer now opens はい。, not はい——.
- **Badges:** Free to download = ダウンロード無料; One-time purchases = 買い切り購入 (V, C; 基本無料（アプリ内課金あり） retired with "Free w/ IAP"). Olive grove eyebrows: 無料 / アプリ内課金.
- **Supporter packs:** Vintner's Patron = 「ワイナリーのパトロン」パック (V, as before); Estate Patron (O) and Roaster's Patron (C) stay English, 「Estate Patron」パック / 「Roaster's Patron」パック (planner 2026-12-13; the apps say エステートパトロン and 焙煎所のパトロン). Generic "supporter pack" = サポーターパック. **Superseded 2026-12-13 (planner, after all nine translators asked): the pages use the name the game shows in this language (`settingsPatronTitle` in the app's ARB): Olive 「エステートパトロン」パック, Coffee 「焙煎所のパトロン」パック.**
- **Comparison page:** "Compare the three games" = 3つのゲームを比較 (footer link, eyebrow); farming and tycoon games = 農園・経営ゲーム; commodity market (C) = コモディティ市場; advertising SDK = 広告SDK; rewarded video = リワード動画; Vintage Report = ヴィンテージ・レポート (app `vintageReportTitle`).

## Inconsistent, to settle

- **Settled with Coffee 2.6.6 (2026-12-22): buyer ladder.** The app says 買い手ランク (`hubLadderTitle`) and no longer はしご or 階段; the page follows.
