# The gaffer guide

*A tour of everything this project does, how it got here, and how to use it.
Last updated 2026-09-16, after v19h (code health and the docs) merged,
which closed the v19 programme. The
README covers setup and reference; this document is for understanding. If you
only read one section, read §12: it is the current to-do list.*

---

## Contents

1. [What gaffer is](#1-what-gaffer-is)
2. [How it works, end to end](#2-how-it-works-end-to-end)
3. [The models](#3-the-models)
4. [The optimizer](#4-the-optimizer)
5. [The web UI, hub by hub](#5-the-web-ui-hub-by-hub)
6. [Your week with the tool](#6-your-week-with-the-tool)
7. [The automation](#7-the-automation)
8. [Everything the CLI can do](#8-everything-the-cli-can-do)
9. [The data it collects and why](#9-the-data-it-collects-and-why)
10. [How the project measures itself](#10-how-the-project-measures-itself)
11. [The version history, v1 to v19h](#11-the-version-history-v1-to-v19h)
12. [What is pending and what was left open](#12-what-is-pending-and-what-was-left-open)
13. [Troubleshooting](#13-troubleshooting)

---

## 1. What gaffer is

Gaffer is an **advisor-only** Fantasy Premier League tool. Every week it
downloads the public FPL data, predicts every player's points with a set of
machine-learned models, plans your transfers several gameweeks ahead with a
mathematical optimizer, and tells you what to do — in the terminal, in an
HTML report, and in a local web app. You apply the advice yourself in the
official FPL app; gaffer never logs in and never touches your team.

Three design principles run through everything:

- **Honesty over polish.** A number the tool cannot back up is not shown.
  Missing data reads as an em dash, never as zero; empty states say *why*
  they are empty; every probability carries its sample size or its error bar
  where one exists.
- **Advice is separate from measurement.** The optimizer produces the plan;
  a large evaluation layer (backtests, replays, calibration reports, the
  decision ledger) grades the plan after the fact and never feeds forward
  silently.
- **Everything degrades gracefully.** No odds key, no news source, no field
  sample, no models trained yet — each layer falls back to the one below it
  and says so, rather than blocking or guessing.

## 2. How it works, end to end

A weekly `gaffer advise` run walks this pipeline:

```
FPL API + banked history ──► feature engineering ──► component models
     (data/)                    (engineer.py)          (LightGBM ×6)
                                                            │
  bookmaker odds ──────────► team model blend               ▼
  injury/news layer ───────► availability pass ──► expected points per
  predicted line-ups (×2)                          player per gameweek
  your own pins                                          │
                                                         ▼
                              MILP optimizer (PuLP → HiGHS/CBC)
                              receding horizon (3 GW default), chips,
                              hits, league tilt, scenario-sweep gating
                                                         │
                                                         ▼
                       reports/gwN-report.html + gwN-advice.json
                       (the web UI reads these same artifacts)
```

Step by step:

1. **Refresh** — pulls the FPL bootstrap, fixtures, your entry, and your
   mini-league into `data/live/`.
2. **Features** — builds per-player-per-fixture rows from three seasons of
   history plus the live season: rolling form, minutes patterns, team
   strength (Elo and Dixon-Coles), fixture difficulty, set-piece duty,
   congestion from cup schedules, manager tenure, Understat xG.
3. **Predict** — six component models produce per-player probabilities and
   rates (see §3), which are assembled into expected points using FPL's own
   scoring table, then corrected by a calibration layer.
4. **News pass** — injury tables, two predicted-line-up sources, the
   official flag and your own pins adjust each player's chance of playing.
   Applied last of all is *your* pin, because you watched the press
   conference and the model did not.
5. **Optimize** — a mixed-integer program picks transfers, captain, bench
   order and chip timing over the receding horizon (see §4). A scenario
   sweep re-solves the board 40 times under calibrated noise and gates out
   moves that only win on a knife-edge.
6. **Report** — terminal summary, HTML report, JSON artifact. The web UI
   serves the same artifacts, so the two never disagree.

## 3. The models

All trained by `gaffer train` into `models/` (LightGBM, one `.joblib` +
`.meta.json` each):

| Model | Predicts |
|---|---|
| **Minutes** | A three-mode outcome per player: did not play / came off the bench / started — giving `p_play`, `p60`, expected minutes. |
| **Attacking** | Goals and assists rates, blended with Understat xG history. |
| **Team** | A Dixon-Coles goals model per fixture: clean-sheet and goals-conceded probabilities, blended with bookmaker odds at a fitted market weight (`models/blend.params.json`, refitted each train; 0.7 when unfitted) when a key is configured. |
| **Defcon** | The probability a player clears the defensive-contribution threshold (the 2025/26 rule), trained only on seasons that carry the component stats; scaled by `p_play` when assembled. |
| **Saves** | Goalkeeper save points. |
| **Bonus** | Bonus points via the BPS system (restated for the 2026/27 rule changes). |
| **Calibration** | A final per-position additive correction to the assembled expected points, scaled by each player's chance of a 60-minute appearance. |

On top of the point estimates, every number carries **uncertainty** (v8g):
the `Range` column is the p25–p75 of what a player might actually score —
football's own variance (much the larger part) plus the model's estimation
error, added in quadrature. The bands are wide (Haaland at 5.9 xPts spans
roughly 2.8–8.7) and that width is the finding, not a bug. Haul (`10+ pts`)
and blank chips are tails of the same distribution.

**Penalties and set pieces** are priced explicitly: an event-based history of
who actually took each penalty, a league conversion rate, and the delivery
share for the non-taker — audited weekly by `gaffer track-pens`.

## 4. The optimizer

A multi-period MILP (PuLP modelling, HiGHS solver, CBC fallback) that plans
the whole squad — transfers, captain, vice, bench order, chip — over a
**receding horizon**: it plans several weeks ahead, you execute only the
first, and next week it re-plans. How many weeks is `[optimizer] horizon`,
**three by default** and bounded 1–8 (`config.py`), and three is what this
tree runs; the Settings tab moves it. Key machinery, in the order it was
earned:

- **Shadow prices for transfers** (v4c): a dynamic program values holding a
  free transfer and charges hits properly across the horizon, so "take a −4
  now" competes fairly with "bank the transfer".
- **The free-transfer rule, as FPL plays it** (hotfix 2026-09-04): one free
  transfer a week, banked to five, and a wildcard or free hit week *carries
  the count over unchanged* — the chip consumes nothing and the week accrues
  nothing, so one FT into the chip is one FT out of it. Gaffer had banked
  the +1, and read a GW2 wildcard as two FTs for GW3. The live count, the
  MILP's wildcard week, the backtest and the plan trace now all say the same
  thing, and a wildcard that fixes nothing is priced at exactly the one
  accrual it forgoes.
- **Chip timing by optimal stopping** (v4c): each unused chip has a
  week-by-week threshold θ — the chip plays when this week's gain clears the
  bar of what waiting could still buy. This was the single biggest measured
  win in the project's history (+73 points over a replayed season). The
  first-half chip set expiring at GW19 is modelled.
- **Scenario-sweep gating** (v4c): the board is re-solved 40 times under
  calibrated noise; a transfer that appears in only a handful of the solves
  is dropped as noise-chasing. The UI shows each move's "% of sims".
- **League tilt λ** (v4d): with a `league_id` configured, the optimizer
  leans toward differentials when you are chasing and toward covering rival
  ownership when you are defending, with a dead-band where the gap is just
  noise. It only tilts which players are *considered* — reported expected
  points are always the raw model numbers. Since v15 exactly one league —
  the **focus** league, `fpl.league_id` unless `[league] focus` in the
  overlay says otherwise — feeds the tilt, and a manual **stance**
  (`[league] stance`: auto, chase, defend, neutral) can override the dial at
  full tilt: chase and defend pin λ to ±`lambda_cap`, neutral pins it to 0,
  which is plain points-max. Both are set from the League page.
- **Minutes-weighted bench, bench order and vice** (v10): the bench slots,
  the reserve keeper and the vice-captain hedge are priced by each player's
  actual chance of appearing rather than population averages, in a two-pass
  solve that pins the XI and captain between passes. Measured worth:
  **+0.38 points per week across the 21 weeks of 2024-25 in which an
  autosub actually fired**, with the reshaping confined to the bench — the
  intended shape.
- **Transfer appetite and the ladder** (v13): two `[optimizer]` keys, `max_hits`
  (default 2) and `max_transfers` (default 15 = no cap), cap what the solver
  may do in any one non-wildcard week, and the Thursday advice, its scenario
  sweep, its alternative plans, its chip table and the season replay all
  solve under them. The **transfer ladder** then prices every rung of
  appetite off the saved board — bank, then 0, 1, 2 and 3 hits — and scores
  each fixed plan on one shared matrix of 2,000 outcome-noise draws, so
  P(a rung beats banking) and P(it is the best) compare only the players
  that differ. Its points are raw XI + captain over the horizon, undecayed
  and untilted, so they can rank the rungs differently from the objective:
  on the GW3 board the extra hits bought points but fewer than four each,
  and the zero-hit rung was the best on raw points at 33% against 20% for
  three hits.
- **Restraint** (v16): the ladder now *decides* how many changes the
  advice commits to. Inside the ladder build a walk starts at the lowest
  rung and steps up one distinct rung at a time only when the higher rung
  beats the lower in at least `[optimizer] hit_bar` of the shared draws
  (default 0.60, three draws in five, bounded 0.5–0.95); it stops at the
  first refusal, and the rung it stops on is the plan the advice serves —
  its moves, XI, bench and expected points, with the rung's own captain
  unless a league-mode note explains the sweep's. Each step carries a
  reason in a fixed precedence — a flagged player, a price fall, a fixture
  grade, a planned chip, else expected points alone — descriptive, never a
  second gate. The objective's own week one rides beside the served plan
  as `objective`, and the CLI, the moves card and the Planning board all
  say what it wanted when the two differ. Measured on the 2024-25 replay
  (`scripts/v7b_replay.py --arm restraint`, three seeds against one raw
  run): raw 1844 points with 15 hits and 65 transfers; restraint 1819 / 1867 / 1819 across seeds 20260901–3 (mean 1835, spread 48) with 5 hits and 45–54 transfers each — nine points behind raw, well inside the seed spread, for a third of the hits.

## 5. The web UI, hub by hub

`uv run gaffer ui` → <http://127.0.0.1:8927>. One process, six hubs, a
fixture ticker alongside, three-state light/dark theme. Everything reads the
artifacts the CLI writes, so most of it works offline. Long jobs (a re-solve,
a retrain) run through a single-lane job runner with live streamed logs.

Every tabbed hub's open tab is in the URL as `?tab=` (v12 W5), so a tab can be
bookmarked or linked to — `/players?tab=watchlist`. Switching tabs replaces the
history entry rather than adding one, so Back leaves the hub instead of walking
backwards through the strip, and a `?tab=` naming a tab the hub does not have
opens the hub's default rather than a blank panel.

### The dark ledger (v14)

The whole UI is drawn in one design language, chosen on 2026-09-04: hairline
rules instead of card boxes, one sans face with tabular figures everywhere a
number appears, and colour spent only where it means something. It is dark by
default; the light theme is the same token set re-declared, so no component
picks a colour twice and nothing is styled for one theme alone. The tokens —
four surfaces, four text weights, the semantic colours with their tints, the
position hues, the turf, two radii — live in
`frontend/src/styles/theme.css`.

Eight rules govern colour, and the rest of the UI follows from them:

1. **Green and rust are directions** relative to something you care about:
   price up or down, better or worse than the plan, an easy or hard fixture,
   in or out, ahead or behind. Never chrome, never emphasis.
2. **Amber is doubt**: availability under 100%, a data warning, a stale feed.
3. **Blue is interaction**: the primary button, the active tab's underline,
   the active nav item, links, a focused input, the selected row. Blue never
   carries data.
4. **Grey is information**: labels, units, context lines, neutral values, a
   fixture of middling difficulty.
5. **The position hues are identity**: the position badge, a tile's stripe,
   the compare panel's header. Never a verdict.
6. **A tint** — a 14% fill behind one cell — may repeat a direction or a
   doubt, never behind a whole row and never on a heading.
7. **A bar** appears only where a magnitude against a known ceiling matters
   *and* several are compared in one view: the ladder's probabilities,
   ownership and EO in the Players table, scenario support in the moves and
   sensitivity tables, the chip threshold meter, the league race gap. Flat
   fill, 6px, no gradient, the number printed beside it.
8. **The turf** is the one patch of colour on any page that means nothing at
   all.

Every page is assembled from the same handful of pieces: a **Section** (a
small uppercase label over a hairline, no border box) holds the content; a
**Stat** is one label, one 22px value with its unit, one context line and an
optional meter; **Button** has three weights and one height and **Segmented**
is the toggle group built from it; a **Chip** is the tinted 2px tag used for
IN/OUT, fixture difficulty, attack/cover and availability; a **Bar** is rule
7; a **Callout** is the note, warning or error strip; **DataTable** is the
one table style every table in the app renders through or matches
class-for-class; and the pitch is muted turf with hairline markings and dark
92px player tiles.

If you change the UI, `frontend/src/kit/tokens.test.ts` is the rule-book your
change is held to: no `rounded-full`, no shadows, no gradients, no raw hex
outside `theme.css` and the shirt/turf tokens, monospace only in the job log
and the plan trace, and none of the retired colour names. Since v18f the
frontend gate is one command — `cd frontend && npm run check` runs `tsc
--noEmit`, vitest, the generated-types drift check and eslint. The visual gate is
a screenshot pass — build the frontend, serve it with
`uv run gaffer ui --no-open-browser --port 8927`, then
`frontend/scripts/shots.sh <stage>` writes the six hubs, and since holiday
F-130 the nine tabs no stage list shot, in both themes to
`.superpowers/shots/<stage>/` (the shell is playwright's
`chromium-headless-shell`; if its cache under `~/Library/Caches/ms-playwright`
has been cleaned, `cd frontend && npx -y playwright@latest install
chromium-headless-shell` restores it and `CHROME_HEADLESS_SHELL=<path>`
points the script at the new version directory; the headless shell needs
`--blink-settings=preferredColorScheme=0` for dark; `--force-dark-mode` does
nothing).

### The six hubs

**This Week** — the answer. The advised XI on a pitch in formation rows,
shirts, C/V armbands, difficulty-tinted next-opponent chips; the bench in
substitution order; the transfer list with attack/cover tags; the captain
sentence telling you where your pick stands against the top-10k field
(cover or attack, with its error bar) and, when the league tilt moved the
armband, the run's own half-sentence saying why (v12 W5); the chip planner's
best week per
chip; the Friday/Tuesday digest cards; a re-run button (full or `--fast`).
The fast one is the `advise-fast` job kind: the same run with the scenario
sweep off.
An **EO lens** toggle tints the pitch by how owned each player is; a
**Table** toggle returns the dense squad table. Under the moves card sits
the **transfer ladder** (v13): one row per rung of hits with the moves, the
cost now and over the horizon, this week's and the horizon's expected
points, and the probabilities; your cap's row is highlighted and the rows
beyond it stay visible but muted; expand a row for that rung's squad and
exactly what the last hit bought; three selects set your max hits, max
transfers and hit bar (saved to `config.local.toml`; since v17e the
options they offer come from the settings rows, so a hand-edited value is
offered too) and rebuild the ladder in a couple of seconds. The moves card's heading names the live count and cap. Since
v16 the moves card also says which rung the walk chose and the one step it
refused, with its share and reason, and — when they differ — what the
objective wanted; the ladder card gains a **Hit bar** select, a *chosen*
chip on the served rung, the walk's steps in words, and a note when a
rebuild at another bar would choose differently. Below the moves sits
**What I did and why** (v16): closed until the deadline, then one of eight
reasons (injury, fixtures, eye test, price, chip, rival, gut, other) and a
line of text for the week you did something other than the advice, closed
again once the review has graded it. The digest cards are replaced by
**The week** (v16): a brief written by the classifier's `claude -p` command
from a facts document off the advice, the ladder, the trace, the ledger and
your note, checked mechanically so every number and every name in it is in
the facts, with a *Write the brief* button; when no brief passed, the card
falls back to the digest with the reason.

**Planning** — the future. Its `?tab=` values, in strip order:
`?tab=timeline`, `?tab=board`, `?tab=whatif`, `?tab=drafts`, `?tab=chips`,
`?tab=ticker`. Six tabs:
- *Board* (v11): the solved horizon laid out week by week — buys, sells,
  prices, hits, chip, and the bank after each week. Price-change warnings
  ride each name. "Try these changes" hands a week to the What-If lab
  prefilled; the board itself never re-solves. A **Plan A / B / C** strip
  (v12 W3) switches between the recommended plan and the two next-best
  *distinct* ones when the run banked any, each labelled with its gap from
  Plan A in the solver's own objective points — signed, so an alternative
  that is ahead of the recommendation says so. **"Why this move"** (v12 W5)
  opens the objective's own terms for that week's transfers — the decayed
  points difference of each swap, the hit charge, the per-transfer friction,
  what a free transfer is worth at the end of the horizon, the terminal
  bank, θ where a chip is played, and the price-timing charge. It is
  accounting over the plan the solver returned, not a comparison against a
  plan it did not make, and it names the terms it does not attribute (the
  captain, vice and bench weightings), so the lines are not meant to add up
  to the week's xPts. Plan A only: B and C came out of different solves.
- *What-If*: lock, ban, force in or **must-sell** players, cap the hits and
  (v13) the transfers, and re-solve the real MILP; the baseline it diffs
  against is solved under your saved caps, so "original" is the plan the
  report served. The transfer ladder is on this tab too, above the
  sensitivity card. Must sell (v12 W3) is the constraint `ban` was
  standing in for: the player goes in the first week of the horizon and the
  bank receives the sale. It is refused inline, before the solve, on someone
  you do not own (use ban), on someone you also locked, banned or forced in,
  and on a free hit, which conjures a squad and so has nobody to sell. The
  diff shows what changed; a sensitivity card re-solves the board twenty
  times under noise so you can tell a robust move from a coin-flip.
- *Drafts*: name a set of what-if constraints, keep up to twelve, compare
  six side by side against today's board.
- *Timeline*: the plan's weeks with difficulty-tinted opponent chips for
  every named player.
- *Chips*: chip thresholds and workbench, plus the **Season outlook**
  (v10b): each chip's best week against its θ bar, the GW19 expiry, and
  any double/blank gameweeks in the published fixture list.
- *Ticker*: the odds-implied fixture difficulty grid.

**Players** — the evidence. Its `?tab=` values, in strip order:
`?tab=explorer`, `?tab=compare`, `?tab=matrix`, `?tab=watchlist`. Four tabs:
- *Explorer*: the full candidate pool with the "why 6.8?" breakdown behind
  every name, uncertainty ranges, haul/blank chips, a **Pin** button (set
  your own p_play/minutes for the week — applied over every other source),
  and a ☆ watchlist star.
- *Compare* (deepened in v11): up to four players side by side — the signed
  expected-points breakdown that visibly sums to the headline, p_play/p60/
  expected minutes, set-piece order, next-six difficulty strip, all three
  ownership numbers (global / your league / top-10k with ±SE), and a radar.
- *Matrix*: the Dixon-Coles fixture matrix.
- *Watchlist* (v12 W5; "starred" or "noted" dates since v19h): the starred players, each with a note you can edit
  (Enter saves it) and an unstar button. This is the only surface that writes
  a note: the explorer's ☆ sends the code and nothing else, and a request
  that says nothing about the note leaves the note and the star date alone.
  The date says "noted" and not "watching since", because saving a note —
  including clearing it — stamps the row with the time you did it.

**League** — every league you are in, and one of them drives the plan.
Its `?tab=` values, in strip order: `?tab=leagues`, `?tab=race`,
`?tab=rivals`, `?tab=whatif`.
The *Leagues* tab (v15) lists your private mini-leagues with rank, size,
last week's move, the gap to first or over second and what the dial *would*
do there, marks the **focus** league — the one whose standings set λ — and
lets you make any other the focus or set the **stance** (Auto · the live
word, Chase, Defend, Neutral) for it; both write through the same settings
overlay the Model tab uses. Public leagues (Overall, country, club) are a
rank line beneath. Click a private league for its *Race*: standings with
win probabilities, the trajectory, what the λ tilt is doing and why — and,
when it is not the focus, a note saying which league sets the plan and what
this one would want, its λ computed from its own standings and tilting
nothing; *Rivals* (each rival's squad, overlap, differentials against you);
*What if* (pin a haul or a blank and re-simulate the league — pricing a
week, not proposing transfers). The win-probability
card is a real Monte Carlo: 2,000 seeded seasons with rivals correlated
through a shared weekly factor, because simulating managers independently
provably overstates every margin. The **Field** panel (v12) prices your week
against 300 synthetic managers drawn from the banked top-10k EO — a green
arrow is beating the field's median week — and states its limits beside the
number: the field is an ownership portfolio rather than a set of legal squads,
and the EO comes from the *previous* gameweek's sample, which is the only one
a scrape can have banked before a deadline. `P(top-10k)` (holiday F-6)
is the chance your banked total plus this simulated week reaches the
10,000th total projected for the gameweek: the last banked threshold plus
the mean weekly rise over the banked weeks before it, so it stays a named
empty state until two gameweeks are banked, and again once the week is under
way, when your total already holds part of it. The overall-rank response is an
empty state until five graded gameweeks.

**Live** — matchday. Your live points with FPL's autosub rules projected,
provisional bonus reconstructed from BPS, a race chart of where your score
is heading against the pre-gameweek plan, and the league places above and
below you with what they need.

**Model** — the mirror. Its header's Refresh data button runs the
`refresh-data` job kind, which pulls the live season and re-writes the
bootstrap snapshots. Its `?tab=` values, in strip order: `?tab=quality`,
`?tab=journal`, `?tab=review`, `?tab=season`, `?tab=history`, `?tab=health`,
`?tab=settings`. Seven tabs:
- *Quality*: holdout metrics, reliability curves (including calibration by
  gameweek — how good the probabilities the tool *actually served* were),
  your points vs the model's per gameweek, last week's biggest misses.
- *Review*: the graded decision ledger — every finished gameweek scored
  across four lanes (transfers, captaincy, bench, chip) against what the
  model would have done, in points and in title odds. Each row also names
  the frozen projection table it was graded against (v12 W5), tagged
  `(late)` when that table cannot be trusted to predate the deadline.
  Since v16 your deviation note sits under the transfers lane ("You said:
  Gut — …") and a **Deviations by reason** table above the rows counts the
  graded gameweeks per reason code with the mean transfers-lane result, so
  the season can say which of your reasons cost and which paid.
- *Season* (v11): the season dashboard — per-lane records and win rates,
  cumulative points left on the bench, accuracy and overall-rank
  trajectories, the calibration trend. Built to fill as the season grades;
  a lane never measured says "never graded", not 0%.
- *Health*: data freshness, model ages, the launchd log, re-run buttons —
  plus (v12) a red banner when the season on disk is not the season your
  config names, the solver's per-position pool sizes, and the last backup
  with its size (or `never — run gaffer backup`). Since holiday F-30 it
  lists each v20 arm's switch (`models.components.BONUS_SEES_ATTACK`,
  `models.dixon_coles.MU_BOUNDS`, `backtest.REPLAY_TEAM_MODEL`, and since
  holiday F-122 `backtest.REPLAY_AVAILABILITY`, since holiday F-91 F-81's
  `models.train.PPLAY_TOP_BIN_STEP`, and since holiday F-92 C3's
  `models.train.HOME_AWAY_SPLITS`) with its state and value,
  under the team model's band, so a screenshot says which switches were on.
- *Journal*: the decision journal with its deadline guard.
- *History*: past runs, expected versus actual, price charts.
- *Settings* (v12 W5): the fourteen settings the UI may edit
  (`web/settings_keys.py`'s `WHITELIST`) — horizon, decay, the bank's value,
  the bench weights, the λ tilt cap, the θ/λ priors switch, the pool size per
  position, the price-timing charge, the availability draw, and since v13 and
  v16 the two caps and the hit bar, since v15 the focus league and the
  stance. It writes `config.local.toml` and **never**
  `config.toml`, which carries the odds API key; one save per field, bounds
  and refusals from the server, and a setting this build does not have is
  named rather than dropped. The note under the form is the server's own
  sentence about what a save reaches.

### The routes behind the hubs

Every path `gaffer ui` serves, as OpenAPI spells it (holiday F-102), each line
read from the router that defines it under `src/gaffer/web/routers/` (or
`web/app.py` for the ping). The total stays pinned in
`tests/test_v11_degradation.py`; `tests/test_guide_routes.py` holds that every
path is named here, and only the table rows name them in backticks, so a row
removed fails it. The POSTs that run something (the question box, the brief,
the ladder rebuild, the drafts' compare and the What-If Lab) answer 202 with a
job id and run as anonymous jobs, not `JOB_KINDS` entries.

| Path | Method | What it serves | Read by |
|---|---|---|---|
| `/api/ping` | GET | `{"ok": true, "app": "gaffer"}`, the liveness check | none (a probe) |
| `/api/advice/latest` | GET | the saved advice payload and its staleness | This Week, Planning, Players |
| `/api/advice/diff` | GET | the "since last run" strip; with `a` and `b`, one week's newest plan against another's (v19e §2.1) | This Week, Model (History) |
| `/api/ask` | POST | one question about this week, answered from the brief's facts (v19f §2.2) | This Week |
| `/api/assets/shirt/{team_code}` | GET | one team's kit, cached locally; the keeper's is its own file | the player card |
| `/api/assets/photo/{player_code}` | GET | one player's face, cached locally | the explain modal |
| `/api/brief` | GET, POST | the newest brief or the digest to fall back on; POST writes one now | This Week |
| `/api/chips` | GET | the chip workbench's read model | Planning (Chips) |
| `/api/components/{gw}` | GET | the saved EP decomposition | This Week, Players (compare) |
| `/api/digest` | GET | the newest of the two banked digests | This Week |
| `/api/confidence` | GET | what the banked record entitles the tool to claim | This Week |
| `/api/decisions/{gw}` | GET, POST | the deviation note (v16 §5) | This Week |
| `/api/drafts` | GET, POST | named constraint sets; a save is validated against today's pool | Planning (Drafts) |
| `/api/drafts/{name}` | DELETE | removes one draft | Planning (Drafts) |
| `/api/drafts/compare` | POST | the drafts' side-by-side re-solve | Planning (Drafts) |
| `/api/fixtures/matrix` | GET | the classic fixture grid, priced by the trained model | Players |
| `/api/fixtures/outlook` | GET | doubles and blanks in the season ahead, read off the published fixture list (v10b §F2a) | Planning |
| `/api/jobs/{kind}` | POST | starts one of the standing job kinds; 404 names the allowed ones | every hub's run button |
| `/api/jobs/current` | GET, DELETE | the job running now (204 when none); DELETE frees its lane (v9c) | every hub's run button, This Week |
| `/api/jobs/{job_id}` | GET | one job's status | every hub's run button |
| `/api/jobs/{job_id}/stream` | GET | every captured line as an event, then `end` | the job log |
| `/api/journal` | GET | the decision journal | Model (Journal) |
| `/api/ladder` | GET, POST | the transfer ladder (v13 §3.2); POST rebuilds it | This Week |
| `/api/news/{gw}` | GET | what the news layer moved | This Week |
| `/api/overrides` | GET, POST | the user's own team news; POST pins one | This Week, Planning, Players |
| `/api/overrides/{code}` | DELETE | unpins one | Planning |
| `/api/plan/{gw}` | GET | the served plan, shaped for the board | Planning |
| `/api/league/leagues` | GET | every league the entry is in, with or without a focus (v15 §5.1) | League, This Week, Model (Settings) |
| `/api/league/race` | GET | the league race | League |
| `/api/league/rivals` | GET | the rivals' summaries | League |
| `/api/league/rivals/{entry_id}` | GET | one rival's intel | League |
| `/api/league/sim` | GET | the simulated league: P(win), P(top 3) | League |
| `/api/league/whatif` | POST | the league re-run with this week's events pinned, apart from the squad What-If Lab | League, This Week |
| `/api/live` | GET | the live gameweek, straight off `live_gw` | Live |
| `/api/chips/plan` | GET | the chip planner, priced in raw points | Planning |
| `/api/history` | GET | past runs, expected against actual, and prices | Model (History) |
| `/api/meta/freshness` | GET | when each of the seven standing jobs last wrote something (v12 W1 §2.9) | Model, the freshness strip |
| `/api/health` | GET | data freshness, model ages and the rest of the Health tab | Model (Health), Planning (Ticker) |
| `/api/fixtures/ticker` | GET | the fixture ticker, a shape adapter over `gaffer.difficulty` (v18d §2) | Planning |
| `/api/misses` | GET | the biggest forecast errors of the last scored week | Model (Quality) |
| `/api/players` | GET | the player browser's rows | Players, This Week, Planning, Model |
| `/api/players/{code}/explain` | GET | the "why 6.8?" explanation for one player | the explain modal |
| `/api/prices/movers` | GET | tonight's price changes among watched players | Planning |
| `/api/quality` | GET | the Model Quality page; 422 with the `gaffer evaluate` sentence when unevaluated | Model (Quality) |
| `/api/model/calibration` | GET | the banked calibration report, or an honest empty one | Model (Quality, Season) |
| `/api/pens` | GET | the penalty tracker artifact, read off disk | Model (Quality) |
| `/api/review` | GET | the banked decision ledger | Model (Review, Season, Quality) |
| `/api/sensitivity` | GET | the banked robustness report for this week's board | Planning |
| `/api/settings` | GET, POST | the fourteen settings the UI may edit; POST writes `config.local.toml` | Model (Settings), League, This Week |
| `/api/watchlist` | GET, POST | the players the manager is watching; POST stars one | Players |
| `/api/watchlist/{code}` | DELETE | unstars one | Players |
| `/api/whatif` | POST | the What-If Lab: the saved MILP re-solved under the user's constraints | Planning |

## 6. Your week with the tool

Assuming the automation is installed (§7), a normal week is mostly reading:

- **Thursday 18:00** — the scheduled run retrains and re-advises. Open the
  UI (or `reports/gwN-report.html`) in the evening and read the plan.
- **Friday 17:00** — the briefing digest arrives as a notification: the
  advised move and captain, players the news layer is unhappy about,
  tonight's likely price changes, one differential.
- **Before the deadline** — if a press conference changes something, **pin**
  the player in the Players explorer (your judgment, applied last) and hit
  re-run; or take the plan to the **What-If lab** and price your own idea
  against the model's. Apply the transfers yourself in the FPL app.
- **Saturday/Sunday** — the *Live* hub while matches are on. The field
  scrape banks the top-10k sample an hour after each deadline day.
- **Tuesday 09:00/09:30** — the review job grades last week's decisions
  into the ledger; the debrief digest summarises it: your score against the
  model's, the worst lane, the hindsight-XI gap, how your title odds moved.
- **Any evening** — the nightly price job banks every player's
  price-predictor reading at 23:15 and the movers card watches your
  watchlist.

Things worth doing occasionally: `gaffer evaluate --calibration` after a few
gameweeks (are the probabilities honest?); the Season tab once grades
accrue; `gaffer league-sim --seeds 1,2,3` when you want the title odds with
error bars; a backtest when you change something and want season-scale
evidence.

### Correcting a set-piece taker (v12)

A **pin** is your judgment about minutes. `data/set_pieces.toml` is your
judgment about who takes the set pieces, for the weeks FPL's feed is behind
the press conference. Copy the template and edit it:

```bash
cp src/gaffer/assets/set_pieces.example.toml data/set_pieces.toml
```

One table per club; takers listed **in order**, by **code**:

```toml
["Arsenal"]
penalties = [232413]        # Eze takes them now; Saka does not
corners   = [232413, 204480]
```

Six things to know, and the template repeats all of them:

- **Codes, not element ids.** Element ids are remapped every summer; codes are
  not. A player's code is printed in the header of his **explain panel**
  (`code 223340`, beside his club and xPts) — click any player row, anywhere
  in the app. That is the only place a code is shown.
- **Quote a header with a space or an apostrophe** — `["Man City"]`,
  `["Nott'm Forest"]`. Bare TOML keys allow neither, and one bad header
  discards the *whole* file, every club in it. The loader prints the line and
  column when that happens, and quoting every header is the safe habit.
- **The header is decorative.** Nothing matches it against a club name; each
  man's club is read off the frame being priced. A code filed under the club
  he left last summer still applies, and two clubs' codes under one header are
  two queues.
- **Listing a club's queue demotes the teammates it leaves out.** For the club
  a listed code plays for, your list *is* the queue — a man you do not name is
  not a taker, whatever FPL published. That is what makes the one line you
  actually want to type mean what you meant by it. An **empty list demotes
  nobody**: it names no code, so it identifies no club, so there is nothing
  for it to be the queue of — it records that you checked and found nobody.
- **Only `penalties` reaches expected points.** `direct_free_kicks` and
  `corners` change the order the player page and the explain panel *serve*,
  and nothing else: there is no free-kick or corner term in the model to move.
- **The "manual" badge is how you check the correction took** — on the player
  row and in the explain panel, beside the three orders, including on a man
  the file demoted (a blank with no badge would read as "FPL has nothing to
  say", which is the opposite of what happened).

Two things the file deliberately does **not** touch. `gaffer track-pens`
records what FPL published and keeps doing so, because a tracker of the feed
that quietly agreed with you would stop being evidence. And the `pen_taker`
training column is built from match history, not from this file — your opinion
prices the coming week, it does not rewrite the past the model learned from.

A missing file, an unparsable one, or one half-edited at 11pm on a Friday are
all "no override": the penalty term is byte-identical to what it was before
the file existed, and the loader says why on stdout rather than failing a run.

## 7. The automation

`./scripts/install_automation.sh` installs nine launchd jobs (re-run it if
the project folder moves — the plists embed the path):

| When | Job | What it does |
|---|---|---|
| Thu 18:00 | `com.gaffer.advise` | `prices`, then `train` then `advise`; logs to `logs/prices.log` and `logs/advise.log`. The price bank comes first so the optimizer's timing term has a same-day log; a failed fetch does not stop the advice. Since v17d `advise` chains the brief, so the Thursday log ends with the brief's line (or its note) and Friday's digest headline comes from the brief. |
| Nightly 23:15 | `com.gaffer.prices` | `prices`: banks every player's price reading; flags likely changes. |
| Daily 17:00 | `com.gaffer.snapshot` | `snapshot`: banks the day's availability state (the corpus a future news model trains on), and since holiday F-4 the top-10k threshold: one standings request, under `[league] field_scrape`. |
| Sat & Sun 18:30 | `com.gaffer.field` | `field-scrape`: samples ~300 top-10k squads; banks their EO with standard errors. |
| Tue 09:00 | `com.gaffer.review` | `review`: grades every gameweek FPL has finalised into the decision ledger. |
| Fri 17:00 | `com.gaffer.digest-friday` | `digest --kind friday`: the briefing. |
| Tue 09:30 | `com.gaffer.digest-tuesday` | `digest --kind tuesday`: the debrief (after the review has banked). |
| Nightly 23:45 | `com.gaffer.backup` | `backup`: tars the ~16 MB no command can rebuild into `~/gaffer-backups`; keeps fourteen. |
| 06:30 & 18:30 | `com.gaffer.core-insights` | `gaffer core-insights` — FPL-Core-Insights per-match stats, published cup/European fixtures and club Elo into `data/core_insights/`. |

Fetched CSVs are cached under `data/raw/core_insights/`. A finished gameweek
is downloaded once; the gameweek being played is re-fetched every run, which
is why this one is scheduled twice a day. To pull a week the publisher
corrected after it went final, run `gaffer core-insights --refresh 3` — the
last three gameweeks of each season, cache ignored.

Check with `launchctl list | grep com.gaffer`. Everything else — `sensitivity`
sweeps, `news-shadow` evaluation, snapshots on demand — runs from UI buttons.

launchd says whether a job is loaded but not when it next fires, so
`scripts/automation_status.py` (holiday F-5) reads each plist's calendar and
prints its next fire time for `./scripts/install_automation.sh --status`.

## 8. Everything the CLI can do

The weekly core:

- `gaffer advise` (and `--fast` to skip the five-minute scenario sweep) —
  since v17d one call to `pipeline.weekly_run` (advise, render, brief; the
  train step is off here because the plist and the user run `gaffer train`
  first), the same body the web advise job runs with the train step on
- `gaffer refresh` — pull latest FPL data
- `gaffer train` — retrain all models
- `gaffer ui [--port N] [--open-browser/--no-open-browser]` — the port to
  serve on (default 8927); opens the UI in your default browser on start.
  `--lan` serves to your whole network and prints a QR code
  for your phone. Reads are open; **writes need a token** (v12), from
  `[web] token` in your config or generated and printed once per run. The QR
  carries it, so a phone that scans the code can write; a device you type the
  bare URL into needs `?token=<it>` once. On loopback there is no token and
  nothing changes.

Standing intelligence:

- `gaffer prices` — tonight's likely price changes, banked
- `gaffer snapshot` — bank today's availability state
- `gaffer field-scrape [--gw N] [--force]` — bank the top-10k sample;
  `--force` re-scrapes a gameweek already banked
- `gaffer core-insights [--refresh N]` — ingest FPL-Core-Insights per-match
  stats, published cup and European fixtures and club Elo into
  `data/core_insights/`; the launchd job runs it twice a day (§7), and
  `--refresh N` re-fetches the last N gameweeks of each season past the
  cache, for a week the publisher corrected after it went final
- `gaffer review` — grade finished gameweeks into the ledger
- `gaffer digest --kind friday|tuesday` — write and notify the digest
- `gaffer brief` (v16) — write this week's brief from the banked advice:
  the same body the web button and the web advise job run; never fails,
  a dead command or a brief that did not pass its check is one printed
  line and the card falls back to the digest
- `gaffer league` / `gaffer live` / `gaffer league-sim [--seeds a,b,c]
  [--n N] [--drift X]` — `--n` simulations per seed (default:
  `league.sim_n`), `--drift` rival drift 0-1 (default: `league.rival_drift`)

Evaluation and research:

- `gaffer evaluate` — the full model scorecard
  (`--calibration` for served-probability reliability, `--news-shadow` for
  the news layer's would-be effect, `--mode current|benchmark` for the
  last-10-slot holdout or train <=2023-24, test 2024-25, `--decompose` to
  run the {model,oracle} x {h1,h3} replay 2x2 instead, `--flag-latency` for
  how much warning a status change gave before the deadline,
  `--presser-grades` for the presser classifier's verdicts against who
  actually started, `--season` and `--start-gw N`, default 5)
- `gaffer backtest --season 2025-26 --horizon 6 --chips` — replay a season
  following the tool's own advice (`--start-gw N`, default 5)
- `gaffer track-pens` — predicted penalty EP against penalties actually taken
- `gaffer diagnose-zeros [--holdout-slots N]` — decompose the error on
  players who blanked; `--holdout-slots` is the gameweek slots to hold out
  (default 10, the evaluation default)

Housekeeping (v12):

- `gaffer backup [--to DIR] [--rsync TARGET]` — one tar of `data/live/`,
  `data/raw/field/`, `data/raw/tier_eo/`, `reports/` and `models/`; keeps the
  newest fourteen locally and never prunes across `--rsync`
- `gaffer tidy [--apply] [--older-than DAYS]` — dry run by default; lists
  replay logs whose report never appeared, stale `logs/*.log`, and (holiday
  F-2) the `reports/projections/` snapshots of a graded week other than the
  one its ledger row names. The backtest orphans came to 54 KB on this
  tree, and it never touches the shared backtest log, the S2 arm logs, the corpus logs,
  `logs/advise.log`, an ungraded week's snapshots or the API snapshots
- `gaffer mcp` — a stdio MCP server for Claude Code:
  `claude mcp add gaffer -- gaffer mcp`. Six read tools, no writes:
  - `projections` — this week's expected points per player, as the Players
    page sees them, narrowed by `position`, `team` (a team code) and `top`.
  - `explain` — why one player's expected points are what they are, the same
    breakdown the Players page shows when you open a row, keyed by the FPL
    player `code`, which is stable across seasons.
  - `whatif` — previews a set of transfers against the saved board: it
    re-solves locally and returns the baseline, the constrained plan and
    their difference; it touches nothing on the FPL site and starts no job.
  - `ledger` — the banked decision ledger, what was advised, what was done
    and how each graded week turned out; `gw` narrows it to one gameweek.
  - `freshness` — how old each of the five standing data sources is, the
    line the UI draws atop every page; answers on a tree with no data.
  - `health` — data files, model ages, the launchd log, the season check and
    the last backup; answers on a tree with no data.
- `cd frontend && npm run types` (v12 W5, one command since v17a) — not a
  `gaffer` subcommand: a developer command. It writes `frontend/src/schemas.json`
  from the live pydantic models and `frontend/src/types.generated.ts` from
  that. **Run it after any change to `src/gaffer/web/schemas.py`** and commit
  both files; `npm run types -- --check` exits 1 naming any file that
  drifted, and the two suites (`tests/test_v12_w5_gen_types.py`,
  `frontend/src/types.generated.test.ts`) fail on the same drift.
  `frontend/src/types.ts` is hand-written and is never overwritten by it

One-time / rollover setup:

- `gaffer build-history` — download the training seasons
- `gaffer understat` / `gaffer cups` — auxiliary history ingestion
- `gaffer calibrate-decisions` / `calibrate-injuries` / `calibrate-noise` —
  rebuild the committed calibration assets from replays and scrapes.
  `calibrate-decisions --start-gw N` (default 5);
  `calibrate-injuries --clubs FILE`, a JSON file of
  {transfermarkt slug: club id} (default `clubs.json`);
  `calibrate-noise --estimation` fits the estimation-only sigma (K=5
  seed-bagged ensemble spread) instead of the residual sigma,
  `--out PATH` says where to write the asset (point it at `reports/` to fit
  a candidate without replacing it), and `--force` overwrites a shipped
  estimation asset with a residual fit, refused without it

## 9. The data it collects and why

All under `data/` (gitignored except one curated file). The point of the
standing collectors is that several future features need a *season* of data
that cannot be backfilled — the tool started banking early:

- `data/history/` — three-plus seasons of per-player-per-GW rows, fixtures,
  Understat, cup dates, closing odds.
- `data/live/price_log.parquet` — every player's price-predictor reading,
  daily. Read by the movers card and the board's warnings; a full season of
  it is what a price-*timing* model would need.
- `data/live/availability_log.parquet` — daily availability snapshots; the
  training corpus for a future news-aware minutes model.
- `data/live/field_eo_log.parquet` + `data/raw/field/` — the top-10k
  effective-ownership log and the anonymised squads behind it. Feeds the EO
  columns, the captain sentence, and the correlated league simulation.
- `data/live/top_threshold_log.parquet` — the season total at overall rank
  10,000, one reading a day (holiday F-4), read off page 200 of the overall
  standings with no entry kept. A gameweek's latest day is its final line;
  `threshold_series(season)` returns that series, and the Field panel's
  `P(top-10k)` reads it (holiday F-6).
- `data/raw/league/` — every rival's squad per finished gameweek (and your
  own), so December can grade September without re-asking the API.
- `reports/decision_ledger.json` — the graded decision record; written
  once per gameweek when results are final, never re-derived.
- `reports/overrides.json`, `watchlist.json`, `drafts.json` — your pins,
  stars and saved what-if scenarios.
- `data/manager_tenures.toml` — the one committed data file: curated EPL
  head-coach spells for the rotation features.

### File by file

Every data file name the code spells, with where it lives and the line from
the module that writes or reads it (holiday F-117; a rail,
`tests/test_guide_data_files.py`, holds the list to the code). A file under
`data/raw/` is an upstream download the code only caches and reads.

- `player_gw.parquet` — `data/history/` and `data/live/`. `data/history.py`:
  "Download + concatenate seasons -> data/history/player_gw.parquet"; the
  refresh writes the live one, which the freshness row reads.
- `field_eo_log.parquet` — `data/live/`; the top-10k EO log above.
- `merged_gw.csv`, `players_raw.csv`, `teams.csv`, `fixtures.csv` —
  `data/raw/vaastav/<season>/`, upstream downloads `data/history.py` caches
  and concatenates into the history.
- `players.csv`, `teams.csv`, `playermatchstats.csv`, `fixtures.csv`,
  `matches.csv` — `data/raw/core_insights/`, upstream downloads from
  FPL-Core-Insights (`data/core_insights.py`: "per-match detail, published cup
  fixtures, club Elo"); `matches.csv` is taken only where no `fixtures.csv`
  shares the gameweek.
- `E0.csv` — `data/raw/football-data/<season>/`, an upstream download
  (`data/match_odds.py`: "One season's `E0.csv`"; a finished season's file is
  fetched once).
- `set_pieces.toml` — `data/`; the set-piece overrides
  (`data/set_piece_overrides.py`); its template ships with the package below.
- `manager_tenures.toml` — `data/`; the committed file above
  (`data/managers.py`).
- `decision_ledger.json` — `reports/`; the graded decision record above
  (`review.py`).
- `decisions.json` — `reports/`; your reason codes and notes per gameweek
  (`decisions.py`).
- `overrides.json`, `watchlist.json`, `drafts.json` — `reports/`; above
  (`artifacts.py`, `watchlist.py`, `drafts.py`).
- `brief_note.json` — `reports/`; `brief.py`: "Why there is no brief for the
  newest gameweek, for the card."
- `journal.json` — `reports/`; the journal (`journal.py`).
- `health.json` — `reports/`; the health record (`tracking.py`).
- `evaluation.json` — `reports/`; `evaluation.py`: "One artifact, three
  independent keys."
- `zeros_diagnostic.json` — `reports/`; the zeros diagnostic
  (`zeros_diagnostic.py`).
- `pen_tracker.json` — `reports/`; the penalty tracker (`pen_tracker.py`).
- `league_sim_history.json` — `reports/`; the league simulation's history
  (`league_sim.py`: "Under `artifacts.REPORTS`").
- `calibration.meta.json` — `models/`; the calibration's `saved_at`, read by
  the Model hub (`web/routers/meta.py`).
- `bootstrap_sample.json`, `understat_overrides.json`, `decision_priors.json`,
  `injury_return_curves.json`, `scenario_noise.json`,
  `set_pieces.example.toml` — `src/gaffer/assets/`, data files shipped with
  the package (`assets/__init__.py`): a real `bootstrap-static` payload, the
  curated `understat_id -> FPL code` table, the calibrated decision priors,
  per-injury return curves and residual-σ table, and the
  `data/set_pieces.toml` template.
- `clubs.json` — the working directory; `cli.py`'s `calibrate-injuries`
  reads it: "JSON file of {transfermarkt slug: club id}."
- `predicted.parquet`, `my_picks.parquet`, `scalars.json` — a recorded
  `inputs/` directory (the golden board's is `tests/data/golden_board/inputs/`);
  `inputs.py`'s `save_inputs` writes "Parquet per frame plus one JSON" so a
  later run can build with no `models/`.

## 10. How the project measures itself

This is the part that separates the project from a heuristics spreadsheet,
and it is worth knowing because you can read the evidence yourself:

- **Every feature faced a gate before shipping.** A pre-registered bar,
  measured on held-out data or a season replay. Features that failed were
  **withdrawn and recorded**, not shipped hopefully — the v5 congestion
  features, the v7 estimation-σ gating, the v10 shrunk-modes arm, v12's
  xG-per-shot head and its `density` minutes arm all died this way, and the
  ROADMAP says so. Twice in v12 a feature that improved its own head's metric
  *lost* season points on the replay, which is why the rule now demands both
  halves up front (CONVENTIONS §9).
- **Season replays with seed spreads.** Claims about season-scale points
  are made under three seed bases with the spread quoted
  (`docs/superpowers/CONVENTIONS.md`), because a single replay's ±120
  points is draw luck.
- **Adversarial review every cycle.** Each merge got an independent
  fix-first review and a re-verification pass; across v9d–v11 alone this
  caught thirteen real defects before they shipped, including several in
  the fixes themselves.
- **The decision ledger grades the tool, not just the model.** Four lanes —
  transfers, captaincy, bench, chip — scored against what the model
  advised, in points and in title-odds terms, with the honesty rules built
  in: a week where you agreed with the model is evidence of nothing, and a
  lane never measured is never "never wrong".
- **Calibration by gameweek** grades the probabilities that were *actually
  served* (from artifacts written before kickoff — a re-run after the
  matches is detected and excluded), not a model refitted in hindsight.

- **A golden board gates every refactor** (v17c). `tests/test_golden_board.py`
  replays one recorded gameweek through the whole weekly solve in a frozen
  working directory and compares the advice, the solve state and (since
  v18b) the ladder byte for byte with committed expected files, on a board
  chosen to carry a restraint
  step taken and refused, a hit, a chip row and a league tilt, so a "no
  diff" is evidence of something (CONVENTIONS §10). It skips, naming the
  file, when the models or the archive on disk are not the ones it was
  recorded under. Since v17g the board also carries a recorded `Inputs` —
  everything the solve was handed for that gameweek, as parquet — so the
  pure half of the pipeline, `build_advice`, is replayed and compared on
  **any** machine, with no `models/` directory at all; only the full
  `run_advise` replay still needs the recorded models. `python -m
  tests.golden_client --write` re-records the board after a retrain, and
  `--inputs` re-records the seam without restamping it. The suite runs
  under `--strict-markers` (holiday F-132), so a marker used in `tests/`
  that `pyproject.toml` does not register fails collection rather than
  letting `-m "not golden"` or `-m "not slow"` deselect nothing silently.
  Every module under `src/gaffer/` opens with a docstring
  (`tests/test_module_docstrings.py`, holiday F-147), as does every
  `tests/test_*.py` save the two orchestrator-only files (the same rail's
  second tree, F-170 and F-171) and every public function under
  `src/gaffer/` (the same rail's function tree, F-193, its allowlist
  holding only the golden and orchestrator-only files since F-194), every
  public class under `src/gaffer/` (its class tree, F-196, whose
  `CLASSES_ALLOWED` holds only the golden and orchestrator-only files since
  F-198) and every public function under `scripts/` (its scripts tree,
  F-199, whose `SCRIPTS_FUNCTIONS_ALLOWED` holds only the orchestrator-only
  `s2_replay.py`); every
  `onClick` in the frontend has a keyboard path (F-146's rail in
  `frontend/src/kit/tokens.test.ts`). Every `kit/`, `api/` and `hubs/`
  module has a test of the same stem (`frontend/src/kit/coverage.test.ts`,
  F-153, scanning `hubs/` since F-155), as every module under `src/gaffer/`
  outside `web/routers/` is named by a test (`tests/test_module_coverage.py`,
  F-165, and every live script since F-174); no hub imports another hub's files
  bar one allowlisted crossing (F-156), no `data-testid` goes unread by a test (F-159) and no `hubs/` or
  `api/` export goes unread outside its file (F-160), each a rail in
  `tokens.test.ts`; a vitest test that prints to the console outside
  `frontend/src/kit/consoleGuard.ts`'s allowlist fails (F-185, the
  allowlist empty since F-187); every API route declares its wire type
  (`tests/test_route_models.py`, F-157); and every npm script is named by
  a doc, CI or another script (`tests/test_npm_scripts.py`, F-162).

**The rails on the docs.** Every test module that reads a doc or a config
file is named here, by rail (`tests/test_guide_rails.py`, holiday F-179,
with an allowlist for the two that only name one in passing). This guide is
held to the code by `tests/test_guide_scripts.py` (every live script named
here, the archived ones in `scripts/archive/README.md`, F-87),
`tests/test_guide_jobs.py` (every job kind, F-96),
`tests/test_launchd_tables.py` (every plist's fire times and command in both
launchd tables, F-97 and F-115), `tests/test_guide_commands.py` (every CLI
command and option in §8 and the README, F-100 and F-105, and every
command invoked by a test beyond `--help`, F-191),
`tests/test_guide_routes.py` (every API route in §5, F-102),
`tests/test_guide_switches.py` (every v20 switch Health lists, F-111),
`tests/test_guide_data_files.py` (every data file the code spells, in §9,
F-117), `tests/test_guide_readings.py` (the readings table's prefixes and
each reading script's pass rule, F-51 and F-125),
`tests/test_guide_timeouts.py` (§13's job timeouts quote the job kinds'
constants, F-141) and `tests/test_guide_history.py` (§11 names every cycle
the ROADMAP ships, F-140). The docs' cross-references are checked by
`tests/test_doc_paths.py` (every file path the docs name exists, F-107),
`tests/test_guide_anchors.py` (every in-page link resolves, F-59 and F-108),
`tests/test_guide_sections.py` (every `§` the docs cite is a heading, F-137),
`tests/test_doc_commands.py` (every `gaffer` command the docs name is real,
F-151), `tests/test_doc_pins.py` (the pins the docs quote match their rails,
F-110), `tests/test_data_gated_tables.py` (the ROADMAP's and §12.2's
data-gated tables hold the same rows, F-124), `tests/test_holiday_cites.py`
(every holiday id the docs cite is a box in `HOLIDAY.md`, F-123, and every
one the code under `src/gaffer/`, `tests/`, `scripts/` and `frontend/src/`
cites since F-177),
`tests/test_holiday_shape.py` (`HOLIDAY.md`'s ids, dependencies, gates and
traces, F-139), `tests/test_roadmap_specs.py` (every spec, plan and research
document is named in the ROADMAP, F-129 and F-176),
`tests/test_spec_gates.py` (every spec since v7b pre-registers its gate,
F-145) and `tests/test_code_cycle_cites.py` (every cycle a comment cites is
one the ROADMAP ships or a spec names, F-149 and F-178). The README is held
by `tests/test_readme_config.py` (`Config`'s defaults, F-104),
`tests/test_readme_modules.py` (every module, F-106) and
`tests/test_readme_frontend.py` (the frontend's directories and hubs,
F-118). `CLAUDE.md`'s rules are held by `tests/test_claude_commands.py` (its
Commands block names real commands and npm scripts, F-131),
`tests/test_ci_gates.py` (CI runs every gate line it names, F-119),
`tests/test_noqa_reasons.py` (every broad `except` and noqa mark gives its reason, F-69 and F-78),
`tests/test_test_names.py` (test names are sentences, F-73) and
`tests/test_tracked_secrets.py` (the secrets rule, F-138). The config files
are held by `tests/test_config_example.py` (`config.example.toml` names every
key `load_config` reads, with `Config`'s defaults, F-103 and F-113),
`tests/test_config_v8a.py` and `tests/test_config_v8c.py` (v8a's `[news]`
and v8c's `[league]` keys documented there), `tests/test_v13_degradation.py`
(v13's ladder caps documented there and in the README),
`tests/test_ruff_target.py` (ruff's target and `.python-version` equal
`requires-python`, F-136; ruff selects the `UP` and `SIM` families, F-188
and F-189, the `C4`, `PIE`, `RET` and `ERA` families, F-201, `BLE` and
`RUF100`, F-204, `PT` with `PT018` ruled out, F-205, `PERF`, `FURB` and
`PYI`, F-206, `PLW`, `PLC` and `PLE` with `PLC0415` ruled out, F-207, `N`,
F-208, `ISC`, `Q` and `TC`, F-209, `PTH`, `DTZ` and `LOG`, F-215, `TRY`
with `TRY003` ruled out, F-216, and `RUF` with `RUF001` to `RUF003` ruled
out, F-217, and `RUF046` kept off `ignore`, F-218),
`tests/test_pytest_markers.py` (every marker registered in
`pyproject.toml`, F-132, and the `filterwarnings` rule that opens with
`error` so a new warning fails its test, F-184),
`tests/test_pulp_filters.py` (the PuLP warning filters fail when PuLP 4 arrives, F-89),
`tests/test_v12_mcp.py` (v12's `mcp` dependency floor),
`tests/test_dependencies.py` (every declared dependency is imported and
every third-party import declared, F-182), its frontend twin
`frontend/src/kit/dependencies.test.ts` (`package.json` against the
frontend's imports both ways, F-183) and
`tests/test_ci_versions.py` (CI's Python and Node versions each read one
pinned file, F-150). `tests/test_v7b_driver.py` holds v7b's rule that
`CONVENTIONS.md` is committed and linked from the ROADMAP. Beside them,
`tests/test_shell_syntax.py` runs `bash -n` on every live bash script in the
inner loop, as CI does on `replay_pair.sh` and `shots.sh` (F-175, after
F-168 and F-173). No rule in `eslint.config.js` is set to `warn`, since
`--max-warnings 0` fails the check on one
(`frontend/src/eslint-config.test.ts`, holiday F-211), and the same file
asserts typescript-eslint's shipped `strict` set is on (F-220). Seven strictness
flags beyond `strict` stay on in `tsconfig.json`
(`frontend/src/tsconfig.test.ts`, F-212 and F-213).

**The drivers in `scripts/`.** `scripts/v7b_replay.py` and
`scripts/replay_pair.sh` run the replays; `scripts/seed_stats.py` reads
banked replay reports back into one multi-seed line, so single seeds run
weeks apart still aggregate; `scripts/s2_replay.py` is v7's gate S2
gated replay (heuristic against estimation σ), kept because the v7 and v12
rails still read it. `scripts/eval_milestone.py` scores the model against
the naive baselines a human would use, the v2 design's gate A. The rest
are one cycle's driver or measurement each, kept because a test still reads
it; a gate driver's docstring holds its pre-registered rule:
`scripts/z1_arms.py` (v7's zeros stratum, gate Z1),
`scripts/v7b_composite.py`, `scripts/v7b_legacy_minutes.py` and
`scripts/v7b_probe.py` (v7b's composite-σ assets, the vendored pre-v5
minutes head and the Q2 probe), `scripts/v8a_arms.py` (v8a's feature arms,
gate G1), `scripts/chip_baserates.py` (v8e's chip valuations against
community base rates, context rather than a gate), `scripts/v10_dnp.py` and
`scripts/v10_shrunk_arm.py` (v10's DNP denominator and the withdrawn
shrunk-modes arm), `scripts/v12_w3_support.py` (v12 W3's captain-support
gate) and `scripts/v12_w4_arms.py` with `scripts/v12_w4_autosub_cf.py`
(v12 W4's role and density arms, prediction and decision halves), and
`scripts/cal_floor.py` (the calibration floor's two arms, read off one set
of weekly refits). Drivers
nothing runs any more live in `scripts/archive/` (v18g).

Where the numbers live: `docs/superpowers/ROADMAP.md` (per-cycle results),
each cycle's spec in `docs/superpowers/specs/` (§Gates/§Outcome sections),
`reports/evaluation.json`, and the Model hub.

### What skips without local data

A cloud clone has no `data/`, `models/` or `reports/`, no built frontend and
a shallow history, so the tests below skip there and a green CI tick proves
less than it reads (holiday F-133, after F-1's rule). Each skips by its own
condition; none is changed by this table, and
`tests/test_guide_skips.py` fails when a file that skips goes unnamed here.

| File | Skips when | What runs it |
|---|---|---|
| `tests/golden_client.py` | `models/` is absent, the board is not recorded, or it was recorded under other inputs | the Mac's golden gate |
| `tests/test_golden_board.py` | the recorded `Inputs` seam is missing | the Mac's golden gate |
| `tests/test_automation_status.py` | `zsh` is not installed (the installer is a zsh script) | the Mac, or any machine with zsh |
| `tests/test_cli.py` | the `gaffer` console script is not installed | any `uv sync`ed clone |
| `tests/test_manager_tenures.py` | no history parquet under `data/` (or the tracked `data/manager_tenures.toml` fails to load) | the Mac, after `gaffer refresh` |
| `tests/test_v10b_degradation.py` | no fixture list (`live/fixtures_all.parquet`) | the Mac, after `gaffer refresh` |
| `tests/test_v10b_fixture_outlook.py` | no fixture list | the Mac, after `gaffer refresh` |
| `tests/test_v10b_outlook_api.py` | no fixture list | the Mac, after `gaffer refresh` |
| `tests/test_v12_w2_degradation.py` | W2's commit range is unreachable | a full clone |
| `tests/test_v12_w3_degradation.py` | W3's commit range is unreachable | a full clone |
| `tests/test_v12_w4_degradation.py` | W4's commit range is unreachable | a full clone |
| `tests/test_v12_w5_degradation.py` | W5's commit range is unreachable | a full clone |
| `tests/test_v19_degradation.py` | no `reports/components_gw*.parquet`, a missing column, or no market-backed row | the Mac, after `gaffer advise` |
| `tests/test_web_packaging.py` | the frontend is not built (`src/gaffer/web/static/`) | a clone after `npm run build` |

## 11. The version history, v1 to v19h

Twenty-odd merge cycles, each spec'd, planned, implemented, gated and
reviewed. Every cycle ran the same way, and knowing the shape tells you where
to look for the evidence behind any feature:

1. **Research** (`docs/superpowers/research/`) — a survey of what is wrong,
   unmined or missing, ranked. Five so far: 2026-08-25 (which produced
   v4–v11), 2026-09-01 (v12), the 2026-09-04 current-state review, the
   2026-09-07 architecture review (the v17 deepening programme) and the
   2026-09-12 final review (the v18 polish programme).
2. **Spec** (`docs/superpowers/specs/`) — the design, with the gate and its
   pass/fail rule written *before* anything runs. The spec is also where the
   results land afterwards: every spec ends in a §Gates or §Outcome section
   with the measured numbers, what was withdrawn, and what was left open.
3. **Plan** (`docs/superpowers/plans/`) — the task list an implementer
   follows, file by file.
4. **Implement, review, gate, merge** — subagents implement; each chunk gets a
   spec-compliance review and a code-quality review; the whole branch gets an
   adversarial fix-first review and a re-verification; the orchestrator runs
   the gate (never the implementer) and merges fast-forward only.
5. **Record** — the ROADMAP block for the cycle, with pins (route, job and
   config-field counts), the suite size, residuals and data-gated items.

Your part in it has been the decisions: which research items to take, the
rulings a plan asks for when it meets a protected file, the arm to flip when
a gate's verdict is close, and the live spot-checks on the running UI that no
test can do. Those rulings are recorded in the spec and ROADMAP blocks by
date.

What each era added:

**v1–v3 — the core (Aug 23–24).** Component models, the MILP with a
receding horizon, `advise`/`backtest`, probability calibration, the odds
blend, league mode v1, the live tracker, and the first web UI.

**v4 — measure, model, decide, compete (Aug 25–26).** The evaluation
harness and benchmark against public models (within ~2% of OpenFPL on
haulers, with half the training data); Understat + Dixon-Coles + devigged
closing odds; then the decision layer — scenario gating, transfer shadow
prices, chip optimal-stopping (+73 pts/season) — and league mode v2 with
the z-derived tilt and EO-aware captaincy.

**v5–v6 — news and the cockpit (Aug 26–27).** The injury/news package
(premierinjuries, FFS predicted line-ups, per-injury-type return curves
from 3,381 scraped spells), the three-mode minutes model, the shadow-first
LLM presser classifier (runs through your Claude subscription with no
tools, logs what it *would* do, serving stays off until the evidence says
otherwise), penalty EP, and the decision-cockpit UI.

**v7 — the command centre and honest noise (Aug 29–30).** The full UI
redesign to six hubs, the streaming job runner, responsiveness, `--lan`,
light theme, fast advise. On the model side, a measurement cycle that
attributed a sign reversal, established the multi-seed standard, and chose
the honest answer (keep the heuristic) over the flattering one.

**v8 — the seven-cycle queue (Aug 30–31).** One sitting: minutes
intelligence (notable-absence damp, presser classifier), field intelligence
(the top-10k scrape and the correlated league Monte Carlo), the decision
loop (four graded lanes, the ledger, the Tuesday job), live matchday
(autosub projection, the race chart), solver trust (pins, sensitivity,
drafts), honest uncertainty (the bands, the calibration cards), and the
daily companion (price log, watchlist, digests).

**v9 — pitch, polish, debt (Aug 31–Sep 1).** The pitch view with shirts
and armbands, identity chips everywhere, toasts and skeletons, the 390px
pass; then the model-debt cycle (red cards priced, the club retro-stamp
leak measured and closed, job cancel/timeout) and v9d (leak fully closed
with the match rate *up*, calibration-by-gameweek monitoring, per-kind job
deadlines).

**v10/v10b — minutes into the solve, EO and chips (Sep 1–2).** The minutes
model finally reaches the optimizer's own weights (+0.38 pts/autosub-week,
measured); RotoWire as a second line-up source merged by pessimism; then
the EO framing (Field% beside EO%, the captain sentence with its ±SE, the
EO lens) and the season chip Outlook fed by a real double/blank-gameweek
detector.

**v11 — the UI trio (Sep 2).** The planner board, the comparison view that
shows the model's working, and the season review dashboard — built empty on
purpose, filling as the season grades.

**v12 — five workstreams in one program (Sep 2–3; closed at `9274f33`).**
One spec, five sequential workstreams, each gated and merged on its own.
W1, hygiene: the "as of" freshness strip, `gaffer backup` and `gaffer tidy`,
a write token for `--lan`, one atomic-write helper to replace what turned out
to be twenty copies of the idiom, `top_n` in config, a season-rollover
refusal, and `gaffer mcp`. W2, the logs we already had: flag-latency and
presser-grading reports off the availability and presser logs, the EO trend,
the nightly price log turned into a price-timing charge on a deferred sale
(ships **on** — the replay was byte-identical with the term live), and the
xG-per-shot arm — measured, and **withdrawn** on the season replay (−28 points)
after the bucket metric liked it. W3, what the solver is allowed to say: Plan
B and Plan C by no-good cuts, the *must-sell* constraint the `ban` switch had
been standing in for, θ as the only chip decision, the availability draw in
the scenario sweep (ships on; captain support 60 → 52.5 on the live board), a
real free-hit re-solve and a wildcard+bench-boost pair. W4, the field: the
FPL-Core-Insights collector, `P(green arrow)` against 300 synthetic managers
drawn from the banked top-10k sample, set-piece overrides in TOML, and two
minutes arms — **`role` shipped, `density` withdrawn** on a pre-registered
two-half rule. W5, the interface: the open tab in the URL, the Settings tab
and the `config.local.toml` overlay it owns, the watchlist's notes, frozen
projection snapshots behind every graded row, "why this move" on the board,
and half of `types.ts` generated from `schemas.py`.

Also in v12: the first news-shadow verdict, four cycles after it was
instrumented — on GW2 the plain FPL flag beat the news layer (Brier 0.1191
vs 0.1276), one gameweek and therefore a residual, but the direction to watch.

**v13 — the transfer ladder** (2026-09-04, one day after v12 closed). The
morning's free-transfer hotfix (§4) regenerated a GW3 board that still
wanted four moves at three hits, and one solve per hit cap showed the
objective and the raw points pointing different ways. The cycle put the
manager's appetite into the tool: `max_hits` / `max_transfers` obeyed by
the advice, the sweep, the alternatives, the chip table, the What-If
baseline and the season replay, and the ladder card that prices every rung
with probabilities from shared draws. Two reviews reshaped it before merge:
the cost column now shows the horizon's hits (a one-hit-per-week plan
spends 12, not 4), the draws are no longer clipped at zero (the clip had
inflated every rung by ~6 points and shrunk the gaps), and the caps the
ladder highlights come from the live config so the selects move the row at
once. Pins after: routes 48, job kinds 12, `Config` fields 57.

**v14 — the dark ledger** (2026-09-05). A design cycle, not a feature one:
no route, no number and no backend line changed. The user's verdict on the
built UI was that it lacked a unified design language, and the four choices
he made from mockups — a dark ledger rather than cards, ink plus tint plus
bars, one sans face with tabular figures and one blue accent, a muted-turf
pitch — became §4's eight colour rules. The branch moved in four stages so
every page moved at once: the token set, then five new kit primitives
(Button, Segmented, Chip, Bar, Callout) with the rest of the kit restyled,
then five reworks by hand (the nav, This Week's tiles, the pitch, the moves
and ladder tables, the button set), then a sweep of every hub and a
`tokens.test.ts` that pins the rules a reader cannot be asked to police.
`Card` kept its name over the new Section rendering, so 100 call sites did
not churn. The gate was the user's approval of headless screenshots of six
hubs in both themes, taken after each of the last three stages; there was no
replay to run. Frontend suite 814 → **866**; pins unchanged.

**v15 — leagues** (2026-09-06). The entry endpoint already listed every
classic league the manager is in; nothing read it. Now the League hub opens
on all of them: the private mini-leagues (the FPL `league_type` flag, no
size rule) in one table with rank, move, gap and the "would chase / would
defend" word (or "would hold" inside the dead-band, holiday F-29; the
gap's direction reads the same totals, holiday F-41, so mid-gameweek an
entry off page one can read ahead of a page-one leader), the
public ones as a rank line. One squad can only be tilted
one way, so exactly one league — the **focus** — reaches the solver, as
before; the others get the full race, rivals and what-if for display, each
computing its own Strategy from its own standings. The user's three
decisions: mini-leagues only, a focus league rather than a blend or an
auto-pick, and a manual stance at full tilt. The stance is one pure
function (`apply_stance`) and one added call in `advise.py`; the focus is
`[league] focus` in the settings overlay resolved into `Config.league_id`,
so no reader of `league_id` changed. Two things the build corrected: the
protected v12 W5 pin that the settings whitelist never names `league_id`
made the focus row a reader named `focus`; and the standings fetch now pages
to your own row instead of stopping at 50 (the user was 80th of 138 the
week before). Routes 48 → **49** (`/api/league/leagues`), `Config` fields
57 → **58** (`stance`); Python 4110 → **4170**, frontend 866 → **893**.
Deferred to a model cycle: a blended stance across leagues.

**v16 — restraint and the brief** (2026-09-07). The user's ask, after a
week of the advice buying and selling more than felt right: let the ladder
decide how much to commit, write down why you deviated, and read the week
as prose. Three pieces. *Restraint*: the walk described in §4, inside
`build_ladder`, reading `hit_bar` through the live config; `advise.py`
(protected, one orchestrator diff shown to the user first) now saves the
components and the solve state, builds the ladder, and serves the chosen
rung's plan through a pure `serve_rung`, keeping the objective's own week
one beside it. *The note*: `reports/decisions.json`, `GET/POST
/api/decisions/{gw}` with the settings endpoint's refusal shape (unknown
reason, text over 280 characters, a future gameweek, before the deadline,
already graded), joined into the Review payload with a by-reason tally.
*The brief*: `brief.py` builds a rounded facts document, runs the presser
classifier's no-tools `claude -p` command, checks every number and every
capitalised name in the reply against the facts (sentence starts, `GW\d`,
the chips' names and a short allow-list exempt), banks the prose keyed by
the advice run's stamp and the prompt version, and is chained after the
web advise job and offered as `gaffer brief`; the Friday digest's headline
becomes the brief's first sentence. Things the build corrected: the
job-kinds pin lives in sixteen protected files, so the brief runs as an
anonymous job like the ladder rebuild (job kinds stay 12); a protected pin
on the objective's expected-points literal made the objective a keyword
dict; the served rung's *own* captain is served unless a note explains the
sweep's, because the objective never saw the rung's buy on its captain
table (Groß over Palmer on the GW4 board); the truth check reads every
string of the facts so a refused step's reason is sayable; and the first
brief called this week's XI points a horizon total, which prompt version 2
now forbids. Routes 49 → **51** (`/api/decisions/{gw}`, `/api/brief`),
`Config` fields 58 → **59** (`hit_bar`); Python 4170 → **4266**, frontend
893 → **910**. R1: raw 1844 points with 15 hits and 65 transfers; restraint 1819 / 1867 / 1819 across seeds 20260901–3 (mean 1835, spread 48) with 5 hits and 45–54 transfers each — nine points behind raw, well inside the seed spread, for a third of the hits.

**v17a — the wire types, one command** (2026-09-07). The first sub-cycle
of the deepening programme that the 2026-09-07 architecture review produced
(`docs/superpowers/plans/2026-09-07-v17-deepening-programme.md`): a tooling
cycle that changes no number. `cd frontend && npm run types` now writes
`schemas.json` and `types.generated.ts` from one module,
`frontend/scripts/gen_types.ts`, which holds the only copy of the compile
options, runs the Python half `scripts/gen_types.py` and compiles the result;
`npm run types -- --check` writes nothing and exits 1 naming every file that
drifted. Node runs the script as written. The vitest drift test imports the
writer's own `render`, CLAUDE.md's twelve-line node one-liner is one command,
and the eleven hand narrowings in `types.ts` stay where they are with their
written reasons. Gated by exercising the lever: a hand edit to each generated
file made the check fail naming that file and the writer cleared it. Pins
unchanged; Python 4266 → **4271**.

**v17b — restraint narrated once, on the server** (2026-09-08). The rung's
name and the step's sentence were written in four places and already
disagreed ("free transfers only" on the CLI, "No hits" in the ladder card).
Now `ladder.py` writes them once: every rung carries `label`, every step
`line`, the served `restraint` block `label`, `hit_cost` and `line`, the
`objective` block `line`; the CLI, the brief's facts, the moves card and
the ladder card render those strings and compose nothing, and a rail proves
the four surfaces carry the same string for every rung key. A v16 advice or
ladder on disk is backfilled on read (`load_ladder`, `ladder.narrated`).
Gated by a paired `gaffer advise --fast` on `main` and the branch that
differed only in the live-input noise a same-code pair also shows, with
every served decision identical. Pins unchanged; Python 4271 → **4288**,
frontend 910 → **923**.

**v17c — the golden board harness** (2026-09-08). The programme's remaining
refactors promise to change no served number, and v17b showed two live
runs minutes apart differ anyway. `tests/golden_client.py` adds the second
adapter behind `run_advise(cfg, client)`: a client that replays recorded
FPL responses, run in a scratch directory whose `config.toml`, Core
Insights, models and archive are the recorded ones (the last two pinned by
SHA-256, so a retrain skips the test with the file named). GW4 recorded
2026-09-08; the board carries two restraint steps taken and one refused, an
objective at two hits, twelve chip rows, a league tilt and a six-week plan.
Gate passed first run: byte-identical twice, every lever floor met, fixture
960 KB, no odds table anywhere. Nothing under `src/` changed. Pins
unchanged; Python 4288 → **4317**, frontend 923.

**v17d — one weekly pipeline module** (2026-09-08). The weekly run was
defined inside an HTTP router, imported from there by the job registry,
and re-assembled by hand in the CLI without the brief, which is why the
Thursday launchd run had no brief. `src/gaffer/pipeline.py` now holds it
once: `weekly_run(cfg, *, client=None, train=True, log=print)` runs train
→ advise → render → brief and returns a `RunResult` whose `record()` is
the job runner's stored dict. The `advise` job kind is defined in
`job_kinds.py` over it (train on), `gaffer advise` calls it with the train
step off (the plist runs `gaffer train` first), and the router keeps
request handling only. The brief gets the config in force rather than a
second read, and its own line now prints before the CLI's banner. Gated
on the golden board plus a parity test that runs the CLI entry and the
job kind over the recorded board with the LLM command stubbed to fixed
prose; passed first run. During the build the plan's "watch it fail" step
retrained the real models, so the golden was re-recorded on `main`'s code
before the gate (spec §10). Pins unchanged; Python 4317 → **4329**,
frontend 923.

**v17e — the config in force, one interface** (2026-09-08). Which value
of a knob was in force depended on which of seven readers a module
called: the loud parser, a cached serving view, and four private readers
that opened `config.toml` themselves, with three caches cleared from two
places. `config.py` is now the only module that opens either TOML file
(an AST rail says so): `config_in_force()` is the one cached,
never-raising read, `invalidate()` the one clearing, `load_config(path)`
the parser the CLI calls loudly. The four readers became fields
(`price_timing`, `xg_per_shot`, `news_lineup_providers`, and
`solver_top_n()` over `top_n`), so the `Config` pin moved 59 → **62**.
Bounds and the refusal sentence are stated once and the settings
registry reads them; the three ladder rows carry offered options, and
the ladder card renders its selects from the settings rows rather than
its own constants. The settings router stopped reading files. Gated on
the golden board (unmoved), a rail, two greps and screenshots; passed
first full run. Python 4329 → **4360**, frontend 923 → **925**.

**v17f — the served plan, owned once** (2026-09-08). "What does the user
see for GW7?" was answered across four modules and the shape of a served
week was written four times: an anonymous dict into `serve_rung`, a
thirteen-key dict out of it, nine fields splatted into `Advice`, and the
plan route re-parsing the file with its own coercers, pricing every move
a second time and running the bank forward because the artifact carried
no money. Now one frozen value, `ServedPlan` (`src/gaffer/served.py`),
owns the moves, the weeks with their prices, hit charge, chip, bank and
trace, the restraint walk, the objective's own week and the
alternatives. Its field names are the artifact's keys, so the write is
one `model_dump` and the read one `model_validate`. `advise` completes
it off the solve state it just saved — so the trace and the
price-timing charge are the ones the solve saw, not tonight's —
and `artifacts.served_plan(gw)` reads it back, filling those fields for
a file written before the cycle from that file's own solve state. The
plan route became a shape adapter: no coercers, no arithmetic, the wire
unchanged, which a recorded `GET /api/plan/4` over the golden board
proved byte for byte. The advice filename is now spelled once, in
`artifacts.py`. Python 4360 → **4369**, frontend 925 → **926**.

**v17g — `build_advice` as a pure module** (2026-09-09). `run_advise` did
two jobs in one 700-line body: fetch the world, then decide. Nothing could
run the deciding half without a network, six trained models and this
machine's own `reports/` directory, so the tests that guarded it asserted
on its *source text* — thirty-five of them read the function with
`inspect.getsource` and matched strings. It is now two functions with a
value between them: `gather_inputs` does the fetching and the disk, and
`build_advice(inputs, cfg)` does the deciding and touches nothing but its
argument. A rail proves that at run time by sealing both spellings of
`open` and rebuilding the board anyway. The thirty-five source pins became
fifty-three tests that assert what the run actually *did*, and the golden
board gained a recorded `Inputs`, so the decision half is now checked on a
machine with no models on it. Asking for purity surfaced seven quiet file
reads on that path — the ladder reloading a parquet and last week's advice,
three chip pricers reading the price log, the ticker reading the fixture
difficulty — each one a chance for a replay to be scored against tonight's
files instead of the recorded gameweek's. All seven now take the value the
run already holds. Nothing changed on screen, and no configuration field
was added. Python 4369 → **4386**, frontend 926 unchanged.

**v17h — This Week's data fetched once; one job hook** (2026-09-09). Every
card on This Week owned its own request, so one render asked the server
seventeen questions — four of them the identical "is a run in flight?", and
two of them the same EP decomposition under two spellings, one of which
fetched every player in the game to read the fifteen in your squad. The
awkward part was that per-card fetching is *right*: it is what lets a card
fail without blanking the page, reload after its own job, and not fetch at
all until its tab is opened. So what changed is the wire underneath, not the
cards: `usePageData` holds one in-flight request and one body per URL, shared
by every card and kept across hub navigations, and each card still calls for
itself and still keeps its own error. Seventeen GETs became fourteen, the
advice is read once across four hubs instead of once per navigation, the
squad-row assembly came out of the hub as a tested pure function, and the two
job hooks became one that streams or polls on its argument alone. The cycle's
own trap is worth knowing if you touch this: the cache holds a body until
something clears it, which is right for an artifact and wrong for a liveness
check — routing "is a run in flight?" through it made a cached 204 permanent,
so the button offered a solve the server could only refuse. That probe now
shares its request without caching its answer.

This closes the v17 deepening programme: eight sub-cycles, none of which
changed a number the advice serves.

**v18a — the gate, back on** (2026-09-12). The first sub-cycle of the v18
polish programme, which the 2026-09-12 final review
(`docs/superpowers/research/2026-09-12-final-review.md`) set up: eight
gated sub-cycles that change no served number. The golden board — the
thing every refactor since v17c is gated on — had been silently skipping
since the Thursday retrain moved the model files. It was re-recorded (the
board itself had not moved), the recorder was fixed so its two modes record
the same Inputs, one loud skip helper replaced three wordings, the pipeline
test runs alone again, and `CLAUDE.md` stopped saying three things that had
been false since v17. Python 4425 → **4427**, frontend 986 unchanged.

**v18b — the advice path tells the truth** (2026-09-12). Three things the
advice path could do quietly, it now cannot. The ladder's guard swallowed
every exception, so a wiring error looked like a different bench; it
catches the domain failures only. The solver fell from HiGHS to the bundled
CBC without a word; the solve state now says so when it happens. And the
"pure" build still read the process-wide config behind its back in four
helpers; each is told the value instead, and a sealed rail refuses any such
read during either half. The ladder joined the golden board as a fourth
file, a `NameError` no test had reached was fixed with one that does, the
report prices hits off the served hit cost, and the brief's note prints
once. Python 4427 → **4445**, frontend 986 unchanged.

**v18c — measurement that has never run** (2026-09-12). The calibration
report had reported "no graded gameweeks" for eleven days because the
command hard-coded last season; it grades two now. The health file's two
numbers, null since the file existed, come from the decision ledger. The
model's own expected goals are banked beside the market-blended value, so
the model cycle can measure from day one. And the two scoring tabs each say
which counterfactual they score, because they give opposite signs for the
same week and both are right. Python 4445 → **4458**, frontend 986 →
**988**.

**v18d — the core out of the web layer** (2026-09-14). The ladder, the
identity tint and the brief had been calling route handlers for a fixture
rating and a trace; the rating is `gaffer/difficulty.py` now and the routes
are shape adapters over the core, so nothing outside `web/` imports the web
layer but the CLI and the MCP server, which exist to. Seven imports that had
been hiding inside function bodies to dodge import cycles are top-level
because what they reached for moved home; the top-level import graph is
acyclic and a rail keeps it so. Six copies of the same 422 became one
`web/coerce.py`, with every sentence unchanged. Python 4458 → **4496**,
frontend 988 unchanged.

**v18e — the loader, finished** (2026-09-14). Every artifact the pages read
comes through the one cache now, so the Model hub asks for the review once
across its tabs instead of three times, and a page that fails says so: a
server error is a red callout with a retry, and the "run `gaffer advise`
first" empty states are kept for the two statuses that mean it (404, and
the 422 every `GafferError` becomes). A boundary around the routes turns a
render crash into a sentence instead of a white screen. Six hubs, twelve
screenshots, not a pixel changed on the happy path. Frontend 988 →
**1058**, Python 4496 unchanged.

**v18f — the surface, correct to the hand** (2026-09-14). The two dialogs
trap and return focus, every table header says what it governs and which
way it is sorted, the ladder's rung opens from the keyboard, and the
colour-only chips carry a word for a screen reader. Six components over
four hundred lines were cut at their natural seams without moving a pixel,
the settings write and the what-if solve exist once each, the first paint
no longer downloads the charting library, and a linter and one `check`
command guard it all. Frontend 1058 → **1098**, Python 4496 unchanged.

**v18g — the suite, one home per rule** (2026-09-14). The Python suite has
a linter with a committed config, one file that pins the job-kind count,
the weekly run's seam order asserted on what the run did rather than on
its source text, one fixture that empties every process-lifetime cache
between tests, a `slow` marker so the inner loop runs in about a minute
with four warnings instead of eleven thousand, and a tracked advice fixture
so it runs on a fresh clone. Python 4496 → **4509**, frontend 1098
unchanged; no number the advice serves moved.

**v18h — the docs, true** (2026-09-14). The last sub-cycle of the polish
programme, and the only one that touches no code. Eight cycles of refactor
had left the written record behind the tree: the GUIDE said the horizon was
six gameweeks when the default is three, counted nine editable settings when
the whitelist holds fourteen, quoted a suite two hundred tests small, and
dated its own to-do list to 2026-09-03; the README had grown into a
thousand-line cycle diary around the reference it was supposed to be, and
still named three config readers v17e deleted. The GUIDE is now true
sentence by sentence against the code, §12 is re-read as of today — three
of its data-gated rows have filled and two residuals closed — and the README
is a front door again: what the tool is, how to set it up, every subcommand,
the configuration with the real defaults, the hubs, the automation, the
tests. The history the diary held is §11's, where it was always meant to be.
No number the advice serves moved, because nothing that computes one was
opened.

**v19a — the week's clock and health** (2026-09-16). The first sub-cycle
of the v19 programme (the surface and the week). This Week's header now
carries a countdown to the deadline whatever the board's staleness, the
reason having moved into the callout; the freshness strip gained the two
daily inputs it could not show, prices and the availability snapshot, and
colours by the ratio of age to each job's cadence rather than by absolute
hours; Model → Health lists every launchd plist with its schedule, last
run and an overdue flag, which on its first live reading named the nightly
prices job four days silent; Live stamps its last successful poll and
offers a manual refresh; the Tuesday digest says when a later gameweek has
finished ungraded instead of re-emitting the last graded one; and the field
scrape moved to 18:30, after any Saturday deadline, the 12:30 slot having
fired an hour before GW4's. No served number moved. Golden 58 passed, 0
skipped; inner loop 4383; frontend 1114.

**v19b — the loop closed** (2026-09-16). The Friday loop is pin, re-run,
apply, and it now happens on one hub with the inputs the Thursday job has:
`weekly_run` banks a same-day price reading before the solve, so the web
re-run, the CLI and the plist share it (ruling 4; the golden stubs the
step); the moves card says how many pins are live, or stored and not
applied; a news line on This Week can pin without a trip to Players; the
cold tree's empty state starts the solve itself; a refused write over LAN
offers a field for the token beneath the sentence; the fixture ticker's
cold clone is an empty state rather than an error; and the Players
explorer no longer fires a fetch before the gameweek is known. The chip
pair's What-If arm was not taken: a pair is two chips and the What-If
request carries one. No served number moved. Golden 62 passed, 0 skipped;
inner loop 4387; frontend 1135.

**v19c — the phone** (2026-09-16). The phone layout designed rather than
merely not broken: a six-item tab bar with the theme control moved above
the freshness strip and the home indicator's inset respected; an icon-only
rail between 768 and 1023 px so a tablet stops double-scrolling; the
Players table allowed past the 1180 px column above 1440; a skip link, an
`id` on the main landmark and card headings at h2; and the four tables a
Thursday reader meets on a phone — moves, squad, ladder rungs, the board's
columns — rendered as stacked rows (`kit/StackedRows`) under the mobile
switch, their desktop markup untouched byte for byte. Screenshots now come
at three widths (`WIDTHS="1400 820 375"`). No served number moved; the
twelve desktop pairs were identical. Frontend 1149.

**v19d — This Week, readable** (2026-09-16). The words stay and stop
standing between the reader and the numbers: a sticky context strip under
This Week's header (gameweek, countdown, captain, moves, points) with
anchors to its six sections; the board's caveat printed once under the
columns rather than under every week; the ladder's and the board's
explanatory prose behind "How to read this" disclosures that open on a
first visit and remember being closed (the ladder's is shared by This Week
and the What-If tab); the moves copied as text, a print stylesheet, and
the gameweek's rendered report served from `reports/` as a static mount,
outside the route pin. No served number moved. Golden 62 passed, 0
skipped; inner loop 4390; frontend 1172.

**v19e — compare and act** (2026-09-16). Two things a reader wanted and
could not do. `GET /api/advice/diff` now takes two gameweeks (`a`, `b`)
beside its same-gameweek form, so the History tab compares any two served
plans and the moves card says "since GW n" in one line; the route existed,
so the route pin stayed at 51. Every squad tile and table row carries a
row menu — lock, ban, must-sell — that lands on Planning → What-If with the
constraint prefilled through the router's location state. No served
number moved. Golden 62 passed, 0 skipped; inner loop 4394; frontend 1184.

**v19f — the question box** (2026-09-16). The reader's second question,
asked under the brief. `POST /api/ask` runs the brief's own no-tools
command over the brief's own facts document and passes the answer through
the brief's truth check, so a number or name not in the facts strikes the
answer through with the offence lines beneath. The question sits after
the facts in a quoted block labelled as words to answer, not instructions,
so an instruction-shaped question cannot rewrite the rules above it;
questions over 500 characters are refused before anything runs. Answers
are session-only and never written to disk. The route pin moved 51 → 52,
the programme's only bump. No served number moved. Golden 62 passed, 0
skipped; inner loop 4406; frontend 1189.

**v19g — the model's free half** (2026-09-16). The replay-free half of
the model cycle's three candidates. Model → Health gains two lines under
Models: the calibration deltas per position, with a position under the
200-row floor named as not fitted, and the team model's band over the
newest banked components with the count of fixtures priced without a
market. Planning → Chips captions each bar with where its threshold came
from (`threshold_source`, served since v12 and read nowhere until now).
A new rail, `tests/test_v19_degradation.py`, pins four calibration keys on
a synthetic fit and holds every market-backed club-fixture inside the
served band `p_cs` 0.02–0.85, `e_gc` 0.15–4.0; every served row is a
strict expected failure, because the bare model breaches the band on the
week the market has not priced (GW7's Spurs and Hull City at 0.95 / 0.06),
and the day v20's clip makes the band hold the test fails by passing and
the mark comes off. Two readings were taken and moved nothing: 34 of 35
availability flags over fourteen snapshot days ended the way the flag
said, and the served plan's price-timing line charges nothing or reads
unknown because a midday solve reads a log dated the night before, so the
candidate for v20 is to bank the price reading minutes before the solve.
No served number moved. Golden 62 passed, 0 skipped; inner loop 4421 with
the one xfail; frontend 1200.

**v19h — code health and the docs** (2026-09-16). The programme's last
sub-cycle, closing the research's code-health list on both sides without a
served number moving. Backend: `starred_at` beside `set_at` on the watchlist,
so the column can say "starred" for a bare star and "noted" for a note; the
decision ledger keyed by season, with the season in force the only one a
reader sees and legacy rows rewritten with the key on the next append;
every broad except in `digest.py`, `ladder.py` and `cli.py` naming what it
swallows, two of them narrowed to the file-and-JSON classes they can raise;
`tidy`'s scope paragraph saying why the API snapshots stay (the FPL client
prunes its own kinds and the odds snapshots are a corpus). A sentence under
1,024 of the 1,031 schema fields, carried into the generated types (the
seven left out are the shared `PlayerRef` fields and the generator's own
fixtures). Frontend: `PitchView` deleted; the Quality tab split into eight
files, pixel for pixel; `useJob`'s two mount probes as one effect with the
honest dependency list; the eight `set-state-in-effect` warnings closed and
pinned at zero with `--max-warnings 0`; `types.ts` audited, nothing
deleted, every narrowing explained. Four rulings: `field_sample` stays (the
field scrape reads it; the `Config` pin is 62, not 61), Live stays off the
page loader (a liveness question must not be cached), no tidy target for
the snapshots, and BLE001 narrows only where the raisers are evident. Full
suite 4581 passed with the one expected failure, golden 62/0, frontend 1201
at zero warnings, eighteen pairs identical.

**The v19 programme, closed.** Eight sub-cycles in two days (2026-09-15 →
16), none changing a served number: the week's clock and the health table
(v19a), the loop closed with a price reading inside `weekly_run` (v19b,
which did not take the chip pair's What-If arm: its design is filed as
`docs/superpowers/specs/2026-10-14-whatif-chip-arm-design.md`, holiday
F-50), the phone (v19c), This Week readable (v19d),
compare and act (v19e), the question box (v19f), the model's free half
(v19g) and this one. The route pin moved once, 51 → 52. What it left for
v20 is the model cycle: the `e_gc`/`p_cs` clip measured against v19g's
band rail, the price reading banked minutes before the solve, the bonus
head, and the replay-gated arms costed in the programme design's §4.

The suite grew from nothing to **4,581 Python + 1,201 frontend tests** along
the way, with a set of degradation rails that pin every honesty rule above
so a future change cannot quietly break one.

The model cycle, v20, opened on 2026-10-07. Its record is
`docs/superpowers/specs/2026-10-07-v20-model-cycle-design.md` (§6 holds what
has run), and the holiday's packages are recorded in `HOLIDAY.md`. The
holiday added two allowlist rails beside the pins: every noqa mark's reason
(`tests/test_noqa_reasons.py`, F-69), which since F-78 reads every code but
`E402` and an import line's `F401`; and test names as sentences
(`tests/test_test_names.py`, F-73), whose allowlist is empty since F-76.
Two more rails came after: F-87's `tests/test_guide_scripts.py` fails when a script
outside `scripts/archive/` goes unnamed in this guide, and F-89's
`tests/test_pulp_filters.py` fails the suite when PuLP 4 arrives, naming
the migration the four filters defer. Four more hold this guide to the
code: F-96's `tests/test_guide_jobs.py` (every job kind), F-97's
`tests/test_launchd_tables.py` (every plist's fire times in both launchd
tables), F-99's `frontend/src/kit/guideTabs.test.ts` (every hub's `?tab=`
value in §5) and F-100's `tests/test_guide_commands.py` (every CLI command
in §8 and the README). Seven more came after: F-102's
`tests/test_guide_routes.py` (every API route in §5), F-103's
`tests/test_config_example.py` (every key `load_config` reads in
`config.example.toml`), F-104's `tests/test_readme_config.py` (`Config`'s
defaults in the README), F-105's option test in
`tests/test_guide_commands.py` (every CLI option in §8), F-106's
`tests/test_readme_modules.py` (every module in the README), F-107's
`tests/test_doc_paths.py` (every file path the docs name) and F-108's
widened `tests/test_guide_anchors.py` (in-page links in the README as
well as here). Ten more came after: F-110's `tests/test_doc_pins.py` (the pins the docs
quote match the rails that hold them), F-111's `tests/test_guide_switches.py`
(every v20 switch Health lists, named in this guide), F-112's widened
`tests/test_doc_paths.py` (`CLAUDE.md`'s paths as well), F-113's default test
in `tests/test_config_example.py` (every commented default in
`config.example.toml` equals `Config`'s), F-114's `tests/test_guide_mcp.py`
(every tool `gaffer mcp` serves, in §8), F-115's command test in
`tests/test_launchd_tables.py` (every plist's `gaffer` command in both
launchd tables), F-116's `tests/test_frontend_paths.py` (every `/api/` path
the frontend fetches is one the server serves), F-117's
`tests/test_guide_data_files.py` (every data file the code spells, in §9),
F-118's `tests/test_readme_frontend.py` (the frontend's directories and hubs
in the README) and F-119's `tests/test_ci_gates.py` (CI runs every gate line
`CLAUDE.md` names). Six more came after: F-121's
`tests/test_schema_sentences.py` (every field of every wire model carries
a sentence), F-123's `tests/test_holiday_cites.py` (every holiday id the
docs cite is a box in `HOLIDAY.md`), F-124's
`tests/test_data_gated_tables.py` (the ROADMAP's and §12.2's data-gated
tables hold the same rows), F-125's rule test in
`tests/test_guide_readings.py` (every reading script with a verdict holds
its pass rule in its docstring), F-126's widened `tests/test_doc_paths.py`
(the v20 spec's and `CONVENTIONS.md`'s paths as well) and F-127's widened
scan in `frontend/src/kit/tokens.test.ts` (`frontend/src/main.tsx`,
`frontend/index.html` and `frontend/vitest.setup.ts` as well). The holiday queue has merged F-1 to F-127
except F-81, F-91 and F-92: F-81 is open as `needs-mac` PR #134 (#107 relanded
linear), and F-91 and F-92 wait on it; F-77, the other `needs-mac`
package, has merged.
`HOLIDAY.md` is the record.

**The calibration floor** (2026-12-22). A position is corrected once it has
100 sixty-minute rows in the last ten gameweeks, down from 200. Forwards and
goalkeepers hold about 200, so the old floor switched their correction off in
about half of all retrains, and forwards then sank in the captain ranking.
Over last season the forwards' shortfall halved (+0.95 to +0.46 points a
start); the season replay showed no harm (+16.6, SE 17.2, K = 5), not a gain.
The change reaches the advice at the next `gaffer train`.

## 12. What is pending and what was left open

**As of 2026-10-19, the model cycle, v20, is open.** v20a closed on
2026-10-13: `role` stays, because Δ = mean(off − on) = +9.2 is inside
2·SE = 41.1 at K = 5. No served number moved and no pin moved (v20 spec
§6.1, `docs/superpowers/specs/2026-10-07-v20-model-cycle-design.md`). The
holiday has shipped the rest of v20's code off, behind switches that
default off: v20c0's harness step zero, `REPLAY_TEAM_MODEL`
(`src/gaffer/backtest.py`, holiday F-7); v20c's clip, `MU_BOUNDS`
(`src/gaffer/models/dixon_coles.py`, F-10); v20b's bonus head,
`BONUS_SEES_ATTACK` (`src/gaffer/models/components.py`, F-18); and C1's
replay half, step one, `REPLAY_AVAILABILITY` (`src/gaffer/backtest.py`,
F-122), beside `REPLAY_TEAM_MODEL`. Beside them
are the replay's lever log lines (F-14, F-64) and the head-half scripts for v20c
(F-13) and v20b (F-15). v20d has no switch, only its scripts (F-12, F-16).
Waiting on the Mac are v20b's and v20c's replays, v20c0's re-baseline and
v20d's Thursday readings. The v20 spec §6.2 records them as empty:
"nothing has run". The holiday's readings, F-86's `TRACE_GAP` the latest,
are listed in §12.5 "The readings" and collected by
`scripts/v20_appendix.py`. The holiday queue has merged F-1 to
F-127 except F-81, F-91 and F-92: F-81 is open as `needs-mac` PR #134
(#107 relanded linear), and F-91 and F-92 wait on it; F-77, the other
`needs-mac` package, has merged. `HOLIDAY.md` is the record. Pins: routes 52
(`tests/test_v11_degradation.py`), job kinds 12
(`tests/test_v12_w1_degradation.py`), `Config` 62
(`tests/test_v13_degradation.py`).

On 2026-09-16, after v19h, nothing was in flight: the v12 program and the
v17, v18 and v19 programmes were all closed, and the model cycle (v20) was
next. What remains falls into six groups, in the order you
would act on them.

### 12.0 First: reload the seven launchd jobs that are not loaded

`launchctl list | grep com.gaffer` on 2026-09-14 showed **two of the nine**
(the user reinstalled on 2026-09-15; that night the prices job still did
not fire, and since v19a Model → Health's jobs table is where that shows):

```
-	0	com.gaffer.backup
-	0	com.gaffer.core-insights
```

`advise`, `prices`, `snapshot`, `field`, `review`, `digest-friday` and
`digest-tuesday` are not loaded on this machine today, and the gaps are
visible in the data: the availability log stops on 2026-09-12, the price log
holds eleven days rather than a season, and three of the rows in 12.2 below
are waiting on collectors that are not running. The fix is one command, and
it is **yours to run** — nothing in this repo installs launch agents on your
behalf:

```bash
./scripts/install_automation.sh
```

Then `launchctl list | grep com.gaffer` should show nine. The script
substitutes the project path into the nine plists in `scripts/`, so re-run
it after moving the folder too.

### 12.1 Things only you can check — the live spot-checks

**v13, the ladder (2026-09-04):** on This Week, the ladder card shows five
rows with the 2-hit row highlighted and the 3-hit row muted; change *Max
hits* to 1 and the highlight moves within a few seconds without a re-run;
expand the 1-hit row and the "what the last hit bought" line names one
extra move and its horizon cost; the moves card heading reads "1 free
transfer · cap 2 hits"; the Settings tab lists the two new rows with source
*local* after the change; the What-If tab's *Max transfers* select at
"bank" re-solves to no moves.

Every cycle's spec ends with a list of checks on the running UI that no test
can do, and v12's were deferred rather than passed (the W5 gate says so in
writing). Run `uv run gaffer ui`, then walk these. The full row-by-row lists
are in `docs/superpowers/ROADMAP.md` under **Open**, and in the spec's
"live spot-checks" sections (`specs/2026-09-01-gaffer-v12-program-design.md`
lines for W1, W3 and W5).

- **The six-hub pass (W5).** Open each hub with a `?tab=` link
  (`/planning?tab=board`, `/players?tab=watchlist`, `/league?tab=rivals`,
  `/model?tab=settings`); each lands on that tab, and Back leaves the hub
  rather than walking the strip.
- **A Settings save round-trip (W5).** `md5 config.toml` before; change one
  value in Model → Settings; `md5 config.toml` after is identical and
  `config.local.toml` now exists with that one key.
- **The watchlist note survives a star (W5).** Write a note in Players →
  Watchlist, then star/unstar the same player in the Explorer: the note and
  its "noted" stamp are untouched.
- **The board (W3).** Plan A / B / C switch when alternatives were banked and
  no strip appears when none were; "Try these changes" lands on What-If with
  sells under *Must sell*; every chip bar reads θ or `flat` and the "Wildcard
  now" verdict names the same bar; the chip table has **no** WC+BB row on
  today's fixture list (correct, not a bug).
- **The field (W4).** League → Field names the EO gameweek as the *previous*
  one and shows `P(green arrow)` with its caveats, and two named empty states
  below it; Model → Health shows a row per Core-Insights table; a
  `data/set_pieces.toml` entry produces the "manual" badge on the player row.
- **Hygiene (W1).** Every hub draws the "as of" strip once; `gaffer ui --lan`
  prints a token and a phone from the bare URL gets a 403 sentence on a
  write; `gaffer tidy` names its files and `gaffer backup` writes ~16 MB;
  `claude mcp add gaffer -- gaffer mcp` answers "top five midfielders".

### 12.2 Waiting on data, not code

Each of these was built, tested and rendered as a named empty state. Nine
rows, with the condition that fills each and where it stands on 2026-09-14
(rows re-read 2026-10-14) —
four have **filled** since the table was written (Elo included), and one is past its date
because the collector behind it is not loaded (12.0):

| Surface | Needs | Where it stands |
|---|---|---|
| Model → Quality: **presser grading** (W2) | a `data_checked` gameweek with classifier verdicts banked *before* its deadline; GW2 had none | **Filled.** GW3 is graded and `presser_log.parquet` holds 1,126 GW3 verdicts, the last of them 2026-09-04, before the deadline. Read it: `gaffer evaluate --presser-grades` |
| Players / captain frame: **EO trend** (W2) | a second gameweek in `field_eo_log.parquet` | **Filled.** The log holds GW2 and GW3 |
| Model → Review: **a row names its projection snapshot** (W5) | the first gameweek graded after the W5 merge; earlier rows keep `null` for ever | **Filled.** GW3's row names `20260904T155104Z`; GW1 and GW2 keep `null` for ever |
| Model → Health: **Elo for 2026-27** (W4) | the archive publisher to fill the `elo` column for this season | **Filled.** `data/core_insights/2026-27/elo.parquet` has rows |
| Model → Quality: **flag latency** (W2) | 14 daily availability snapshots plus one graded gameweek they cover | **Past due** (expected ~2026-09-13). On 2026-09-14 thirteen snapshot days were banked, 08-30 → 09-12 with 09-07 missing, and the 17:00 job had not run since: it is one of the seven in 12.0. The reading is `gaffer evaluate --flag-latency`, printed as a `FLAG_LATENCY` line by `scripts/evaluate_lines.py` (holiday F-46) |
| Planning → Board: **the price-timing line shows a number** (W5) | `[optimizer] price_timing` on (it is, by default) *and* a nightly price log long enough to return a row per owned player | Eleven days banked on 2026-09-14; the 23:15 job is one of the seven in 12.0. Whether the term charged is read per Thursday run by `scripts/v20d_runs.py` (holiday F-16, its `V20D_RUN` and `V20D_ROW` lines) |
| League → Field: **expected overall-rank change** (W4) | 5 graded gameweeks carrying both `my_points` and `overall_rank`; GW1's rank is null | 2 of 5 on 2026-09-14 (GW2, GW3) — ~GW6. GW1's null rank is filled from the banked entry history by `scripts/backfill_overall_rank.py` (holiday F-33; a dry run by default, `--write` banks it) |
| Planning → Chips: **WC + BB pair row** (W3) | a `[dgw]` entry in `data/chip_scenarios.toml`, which the writer only creates from a real double in the published list | Absent, correctly: the published list has no double. The first rearrangement FPL announces |
| League → Field: **`P(top-10k)`** (W4) | a top-10k weekly score-threshold series; no source gaffer reads had one | Banking since holiday F-4 (`data/live/top_threshold_log.parquet`, daily); the row reads it since F-6 and waits only for two banked gameweeks; `scripts/top10k_projection.py` (holiday F-35) backtests F-6's projection rule on the banked weeks |

Two verdicts also accrue by gameweek rather than by code: `gaffer evaluate
--news-shadow` has its second reading available now that GW3 is graded
(GW2's said the plain flag was ahead), and the presser classifier's serving
decision waits on somebody reading the grading report the first row above
now has the data for. `uv run python scripts/evaluate_lines.py` (holiday
F-46) prints the news-shadow verdict and the flag-latency report from
`reports/evaluation.json` as `NEWS_SHADOW_GW`, `NEWS_SHADOW` and
`FLAG_LATENCY` lines, which `scripts/v20_appendix.py` collects, so each
reading is transcribed the day it prints.

### 12.3 One experiment, run and closed

**The K ≥ 5 role-on-vs-off replay ran on 2026-10-13 (v20a):
`role` stays.** W4 shipped the `role_wb_share` minutes feature on its
pre-registered rule, but a post-hoc three-seed replay with the feature on
scored −27 on the mean (`[1813, 1847, 1846]` vs `[1798, 1917, 1872]`), inside
the spread, and the question was whether −27 was real. At K = 5, seeds
20260901 to 05, `main` at `10952eb` (role on) against `v20a-role-off` at
`fbd60df` (`ROLE_FEATURES` out of `MINUTES_FEATURES`, the features still
built): on `[1834, 1911, 1903, 1800, 1796]` mean 1848.8, off `[1848, 1873,
1866, 1862, 1841]` mean 1858.0; paired off − on `[+14, −38, −37, +62, +45]`,
Δ = +9.2, SE 20.6, inside 2·SE = 41.1, so under the spec's rule
(`specs/2026-10-07-v20-model-cycle-design.md` §2 v20a, evidence in v20 spec
§6.1) the feature is kept and the experiment is closed; the −27 sat inside the
seed spread.
Recorded, not concluded (CONVENTIONS §5): the on side's spread was 115 to
the off side's 32. No further role replay runs in this programme. It
remains the second time a head-metric gain did not show up as season
points (xG-per-shot was the first), which is why CONVENTIONS §9 requires
both halves up front.

How it was run: `scripts/replay_pair.sh v20a-role` from the branch
worktree, `SEEDS=20260901,…,20260905 CONCURRENT=0`, under `caffeinate -i`,
with `config.toml`, `models/` and `data/` symlinked to the primary checkout
and `data/core_insights/` (2024-25, 2025-26, 2026-27, collected 2026-10-12)
named in the write-up (CONVENTIONS §1). About twenty minutes a seed a side
on this machine.

### 12.4 Deliberately open — recorded, not fixed

These are known, bounded, and each has a reason it was left. None blocks
weekly use.

- **The presser classifier only logs.** Serving stays off until the grading
  report (12.2) has a few gameweeks in it. Its first gameweek is there now;
  its serving rule is pre-registered and read by `scripts/presser_serve.py`
  (holiday F-38: `PRESSER_GW`/`PRESSER_SERVE`), the Mac's to run; serving
  itself is a model-cycle arm.
- **The trace does not attribute the squad-side terms**, so its lines do not
  sum to the week's xPts; the caption says that too (its share is read by
  `scripts/trace_gap.py`, holiday F-86).
- **Plans B and C are not re-scored under Plan A's own coefficients**, so a
  small gap of either sign can be two coefficient sets rather than two plans.
- **The free hit re-solve excludes horizon effects** (pricing them needs a
  two-branch horizon solve).
- **`projection_snapshot` fills forward only** — grades are banked and never
  rewritten, so rows from before v12 W5 keep `null`. `overall_rank` no
  longer does (holiday F-33): `scripts/backfill_overall_rank.py` fills a
  null rank from the banked entry history (dry run by default, `--write`
  banks it through `review.append_ledger`); the snapshot has no public
  source to fill it from.
- ~~The decision ledger has no season key~~ — closed in v19h: rows carry
  `season`, readers see the season in force.
- ~~The watchlist has no "starred at"~~ — closed in v19h: `starred_at` is
  written once and preserved; the column says "starred" or "noted".
- ~~`reports/projections/` is never pruned~~ — closed by holiday F-2:
  `gaffer tidy` names the snapshots of a graded week other than the one its
  ledger row names, and keeps every ungraded week whole. The timestamped
  API snapshots at the top of `data/raw/` are not a target either (v19h
  §1): the FPL client prunes its own kinds to twenty, and the `odds-*` and
  `ags-*` files are the corpus the anytime-scorer weight waits a season for.
- ~~The web "re-run" button does not bank a same-day price reading~~ —
  banked since v19b (`weekly_run` banks before the solve), and holiday F-3
  closed the half that was left: the bank now clears the price-fall cache,
  so a plan page read earlier the same day no longer hands the solve the
  pre-bank (stale, so empty) table.
- **The chip pair's "Try it" card has no What-If arm** (the arm is written
  out in `docs/superpowers/specs/2026-10-14-whatif-chip-arm-design.md`,
  holiday F-36 and F-50: `bb_gw` on `WhatIfRequest`,
  validation and solve in `web/routers/whatif.py`, orchestrator-only, and a
  scoring fix in its `summary()`; Anu applies it as a `needs-mac` package).
- **The What-If lab's `summary()` counts a bench boost and a triple captain
  in every horizon week**, not only the chip's week, so a lone chip over a
  multi-week horizon is over-scored. Open, orchestrator-only
  (`web/routers/whatif.py`); the fix is hunk 2 of
  `docs/superpowers/specs/2026-10-14-whatif-chip-arm-design.md` (holiday F-36, F-50).
- ~~The generated `types.ts` half lost the client's field comments~~ —
  closed in v19h, and finished by holiday F-121: every one of the 1,036
  fields of the models `schemas.py` defines carries a sentence the
  generator copies into `types.generated.ts`, held by
  `tests/test_schema_sentences.py`.
- **`density_pub_7d` is built on both seams and fed to no head**, kept for a
  later re-measure with a replay half of its own; its head half is
  `scripts/density_head.py` (holiday F-32), the Mac's to run; the replay
  half waits on a pass.
- ~~The light theme's turf reads more saturated than the mockup~~ (v14) —
  ruled by holiday F-48: the v14 spec names both values, `--color-turf`
  `#1b3a2b` dark and `#2f6b45` light, and the light one ships as the spec's.
  Kept by default on 2026-10-14; a screenshot pair decides otherwise (a
  desaturated value nearer the mockup is the alternative, and changing it is
  a decision rather than a fix).
- ~~The empty state's shell command borrows the browser's monospace face~~
  (v14) — closed by holiday F-11: its `<code>` and the overrides card's name
  `font-sans`, and `tokens.test.ts` fails any `<code>` in `hubs/` or `kit/`
  that names no face.
- ~~The overview's "would" word is gap-sign only~~ (v15) — closed by
  holiday F-29: `would` is `compute_strategy`'s stance on the one standings
  page the overview already fetches (`history=None`, so every sigma is the
  fallback), so a gap inside `z_deadband` reads `neutral`, rendered "would
  hold". The history-fed dial still appears when the league is opened.
- ~~The chip step reason needs a `chip_plan` on the solve state~~ (v16) —
  closed by holiday F-71: a state with no `chip_plan` key (written before
  v16) takes the same `{gw, chip}` rows from the `play_now` rows of its
  gameweek's saved advice `chip_table` (`ladder._chip_plan_from_advice`). An
  empty list on the state is still an answer and is kept; no advice, or one
  that will not read, plans no chip as before.
- **Sentence-initial names escape the truth check when no bootstrap
  snapshot is on disk** (v16; narrowed by holiday F-23 and F-27): English
  capitalises sentence starts, so `check_brief` skips a sentence's first
  word unless it is given `known_names`, when an opener in that set and
  not in the facts is an offence. `run_brief` passes `season_names()`, the
  `web_name` and `second_name` of every player in the newest
  `data/raw/bootstrap-*.json`, so the openers are checked whenever a
  refresh has left a snapshot; with none (a fresh clone) it passes `None`
  and the openers go unchecked, as before. The prompt forbids opening a
  sentence with a player's name, and the check catches the same name
  anywhere else.
- **The walk can step past the objective's own hit count** (v16): the
  policy is symmetric by design — on the GW4 board it served one hit where
  the objective wanted none, on a 60.25% share — and the replay in §4 is
  the evidence it is net positive over a season. A rule that the walk
  never goes above the objective's hits is a one-line candidate if a
  season says otherwise; the season's count is read by
  `scripts/walk_hits.py` (holiday F-25: `WALK_HITS`, an arm iff three or
  more gameweeks stepped above).

Carried out of the v17 and v18 programmes, all of them small:

- **The ladder's three config reads are on the router's path** (v18b), left
  there by design: the sealed rail covers `gather_inputs` and
  `build_advice`, and `build_ladder` is called from the route.
- ~~**Two private reaches across modules survive** (v18d)~~ — closed: the
  holiday's F-8 made `journal.code_of_element` and `data.cups.cached_get`
  public and had `routers/meta.py` read the health file through
  `tracking.latest_health`; F-28 made `artifacts.history_stamp` and
  `config.source_of` public for `journal` and `routers/settings`.
- **The calibration block's `p_cs` stays cumulative-only** (v18c) until a
  gameweek carries 30 club-fixtures, which none will; a per-two-gameweek
  window is a model-cycle candidate. A two-gameweek window is read by
  `scripts/pcs_window.py` (holiday F-26: `PCS_WINDOWS`), a card only if
  every complete window clears the floor.
- ~~Eight `react-hooks` set-state-in-effect warnings~~ — closed in v19h,
  each by the mechanism that fit its site, and pinned at zero by
  `--max-warnings 0`. (`FixtureTicker`'s
  cold-clone sentence came in v19b §2.6.)
- ~~Four singleton warnings in the Python suite~~ (v18g) — closed at source
  by holiday F-22 (the two off the golden path) and F-24 (`ladder.p_best`'s
  0/0 on a NaN draw, `data/match_odds.py`'s two date forms named). The four
  PuLP filters stay deferred until PuLP 4; `tests/test_advise.py` runs for
  3.4 s on its own.

### 12.5 Not planned — what the research proposed and v12 did not take

Nothing below is spec'd or committed. It is the candidate list a next
brainstorm would start from, in the order the 2026-09-01 research ranked it
(`docs/superpowers/research/2026-09-01-polish-and-improvement-research.md`):

1. **News-layer ablation against the plain FPL flag (C1).** The research
   called this the most important experiment in the document, and the GW2
   news-shadow reading points the same way. It could retire the v5/v6 news
   subsystem or justify it; either answer is worth having. Gate on the
   blanks and zeros buckets *and* a K ≥ 5 replay. (The replay half's coverage
   is read by `scripts/c1_replay_cover.py`, holiday F-79; its switch,
   `backtest.REPLAY_AVAILABILITY`, shipped off in holiday F-122.)
2. ~~**The K ≥ 5 role replay** (12.3)~~ — ran 2026-10-13 (v20a): `role`
   stays, the minutes model ships as it is.
3. ~~A top-10k score-threshold scrape~~ — banked daily since holiday F-4,
   and read by the Field panel's `P(top-10k)` row since F-6.
4. **`p_play` top-bin recalibration (C2)** — 0.936 predicted vs 0.912
   observed on n=1519; an isotonic step, tiny and measurable.
5. **Home/away rolling splits (C3)** — cheap, never in any arm.
6. **A "days since status last changed" `p_play` feature** off the
   availability log (B1's second half), once the flag-latency report has
   shown the log carries the signal.
7. **Housekeeping follow-ups** from 12.4: ~~`tidy` for the API snapshots
   above all~~ (v19h §1 and holiday F-2: the snapshots are a corpus `tidy`
   never targets), ~~the ledger season key~~ (v19h), ~~`starred_at`~~
   (v19h), ~~the `schemas.py` docstrings~~ (v19h), the chip pair's What-If
   arm (holiday F-36's note, filed as
   `docs/superpowers/specs/2026-10-14-whatif-chip-arm-design.md` by F-50),
   ~~the web button banking prices~~ (holiday F-3), and ~~the four private
   reaches v18d recorded~~ (holiday F-8 and F-28).
8. **FotMob as an xG fallback (B8)** — only if Understat goes down (its
   reading is `scripts/b8_understat_cover.py`, holiday F-80).

Still rejected, and the research confirmed it: referee and weather, price
chasing, per-player finishing multipliers, a longer horizon, transformer news
sentiment, the withdrawn minutes arms as they were, write tools on the MCP
server, a UI that edits `config.toml`.

#### The readings

The holiday wrote one read-only script per open question it could measure
without a model cycle. Each prints one-line readings the night shift pastes
into the v20 spec's §6, never retypes (v20 spec §3), and
`scripts/v20_appendix.py` collects them from the logs. Every prefix below is
one its `READINGS` collects; `tests/test_guide_readings.py` parses this table
and fails if one is not. A script with a verdict holds its pass rule in its
docstring, written before it ran; `evaluate_lines` and
`backfill_overall_rank` report rather than decide. A verdict is a **card** (a reading the app could
show), an **arm** (a model-cycle arm, the Mac's) or a **ruling** (Anu's
call).

| Command (`uv run python …`) | Prints | Answers | Verdict |
|---|---|---|---|
| `scripts/c1_news_buckets.py` (holiday F-19) | `C1_BUCKETS` | 12.5 item 1, ROADMAP candidate 1 | arm: the news-layer ablation |
| `scripts/c1_replay_cover.py` (holiday F-79) | `C1_COVER` | 12.5 item 1's replay half, ROADMAP candidate 1 | arm: whether the replay half is runnable |
| `scripts/c2_pplay_bins.py` (holiday F-17) | `C2_PPLAY` | 12.5 item 4, ROADMAP candidate 4 | arm: the top-bin step |
| `scripts/c3_home_away.py` (holiday F-20) | `C3_HOME_AWAY` | 12.5 item 5, ROADMAP candidate 5 | arm: the home/away splits |
| `scripts/b1_status_age.py` (holiday F-21) | `B1_STATUS_AGE` | 12.5 item 6, ROADMAP candidate 6 | arm: the status-age feature |
| `scripts/b8_understat_cover.py` (holiday F-80) | `B8_UNDERSTAT` | 12.5 item 8, ROADMAP candidate 8 | ruling: whether the FotMob fallback earns a spec |
| `scripts/density_head.py` (holiday F-32) | `DENSITY_HEAD` | 12.4's `density_pub_7d` line | arm: its replay half |
| `scripts/top10k_projection.py` (holiday F-35) | `TOP10K_PROJ` | ROADMAP candidate 3's remainder, the Data-gated `P(top-10k)` row | ruling: which projection rule the row uses |
| `scripts/walk_hits.py` (holiday F-25) | `WALK_HITS_GW`, `WALK_HITS` | 12.4's v16 walk-hits line | arm: restraint bounded by the objective |
| `scripts/trace_gap.py` (holiday F-86) | `TRACE_GAP`, `TRACE_GAPS` | 12.4's trace line, ROADMAP "Residuals carried out of v12" | ruling: whether the caption carries the squad-side share |
| `scripts/pcs_window.py` (holiday F-26) | `PCS_WINDOW`, `PCS_WINDOWS` | 12.4's v18c `p_cs` line | card: a per-window `p_cs` row |
| `scripts/presser_serve.py` (holiday F-38) | `PRESSER_GW`, `PRESSER_SERVE` | 12.4's presser serving line, 12.2's serving decision | arm: serving the classifier |
| `scripts/evaluate_lines.py` (holiday F-46) | `NEWS_SHADOW_GW`, `NEWS_SHADOW`, `FLAG_LATENCY` | 12.2's accruing verdicts and flag-latency row | card: reports the Quality card's own verdicts, decides none |
| `scripts/league_blend.py` (holiday F-72) | `LEAGUE_BLEND` | ROADMAP candidate 9, the blended league stance | arm: the blend's replay |
| `scripts/backfill_overall_rank.py` (holiday F-33; `--write` banks) | `BACKFILL_RANK` | 12.4's fill-forward `overall_rank` line, 12.2's overall-rank row | card: fills the Field panel's overall-rank row, decides none |
| `scripts/v20_appendix.py` (holiday F-34, F-40) | collects the lines above and the v20 arms' lines; prints none of its own | v20 spec §3 | — |

The v20 arms' head halves have a script each, outside the table because
their verdicts are the arms' own (v20 spec §2): `scripts/v20b_head.py`
prints `V20B_HEAD` (does the bonus head gain from seeing goals),
`scripts/v20c_head.py` prints `V20C_HEAD` (does the Dixon-Coles clip cost
calibration) and `scripts/v20d_brier.py` prints `V20D_BRIER` (is the price
term's probability worth its charge); `scripts/v20_appendix.py` collects all
three.

## 13. Troubleshooting

- **Fresh clone shows "frontend not built"** — `cd frontend && npm install
  && npm run build` once; end users of the wheel never need node.
- **`advise` refuses to run** — models missing (`gaffer train`) or
  `fpl.entry_id` unset in `config.toml`.
- **A job seems stuck in the UI** — the runner reaps a wedged holder
  automatically (120 s for fast kinds, 30 min for slow ones), or free the
  lane yourself: `DELETE /api/jobs/current`. Never run the UI with
  multiple workers — the job system is single-process by contract.
- **League/Live pages error offline** — they are the only pages that need
  the live FPL API; everything else reads local artifacts.
- **Season rollover** — append the finished season to `train_seasons`
  *and* bump `current_season` together, then `gaffer build-history` and
  `gaffer train`. The README's Retraining section explains why both. Since
  v12, `gaffer refresh` **refuses** to ingest a season `current_season` does
  not name, printing both values and both keys. Editing `current_season` in
  the `[data]` block of `config.toml` is the remedy, and it is the only
  one: there is no escape flag, deliberately, because the failure it prevents
  (August rows written under last season's index, then trained on) is silent,
  and a `--force` would be reached for on exactly the morning it matters.
- **Writes fail from your phone on `--lan`** — the page needs the write
  token. Scan the QR code rather than typing the URL, or open it once with
  `?token=<the token in the banner>`; the page stores it. A refusal is a 403
  with a sentence naming the header, not a silent failure.
- **Moved the project folder** — re-run `scripts/install_automation.sh`
  (plists embed the path).
- **Price job fires at the wrong time** — it is scheduled in *local* time
  for a UK-midnight event; adjust `scripts/com.gaffer.prices.plist` if you
  are not on UK time.

---

*Deeper reading: `README.md` (setup and reference),
`docs/superpowers/ROADMAP.md` (every cycle with its measured results),
`docs/superpowers/specs/` (per-cycle designs with gate numbers),
`docs/superpowers/CONVENTIONS.md` (the measurement rules).*
