# Gaffer roadmap & task tracker

One place to see what's shipped and what's left. **Open** is the index of
everything not yet done; **Shipped** is one block per cycle, in order, each
carrying its measured results, pins, residuals and data-gated boxes. The
checkboxes live in the cycle blocks — flip one there when its condition
fills, and the index below points at them. Measurement rules every cycle
follows: `CONVENTIONS.md`. For the same material written for a reader rather
than an auditor, `docs/GUIDE.md` §11–12.

## Where things stand (2026-10-24)

**The model cycle, v20, is open.** v20a closed on 2026-10-13: `role`
stays, because Δ = mean(off − on) = +9.2 is inside 2·SE = 41.1 at K = 5. No
served number moved and no pin moved (`specs/2026-10-07-v20-model-cycle-design.md`
§6.1). The holiday has shipped the rest of v20's code off, behind switches
that default off: v20c0's harness step zero, `REPLAY_TEAM_MODEL`
(`src/gaffer/backtest.py`, holiday F-7); v20c's clip, `MU_BOUNDS`
(`src/gaffer/models/dixon_coles.py`, F-10); v20b's bonus head,
`BONUS_SEES_ATTACK` (`src/gaffer/models/components.py`, F-18); and C1's
replay half, step one, `REPLAY_AVAILABILITY` (`src/gaffer/backtest.py`,
F-122), beside `REPLAY_TEAM_MODEL`; and C2's top-bin `p_play` step,
`PPLAY_TOP_BIN_STEP` (`src/gaffer/models/train.py`, F-81, merged from the
Mac as #134). Beside them
are the replay's lever log lines (F-14, F-64) and the head-half scripts for v20c
(F-13) and v20b (F-15). v20d has no switch, only its scripts (F-12, F-16).
Waiting on the Mac are v20b's and v20c's replays, v20c0's re-baseline and
v20d's Thursday readings. §6.2 records them as empty: "nothing has run".
The holiday's readings, F-79's `C1_COVER`, F-80's `B8_UNDERSTAT` and
F-86's `TRACE_GAP` among them, are listed in `docs/GUIDE.md` §12.5
"The readings" and collected by `scripts/v20_appendix.py`. The holiday queue has merged F-1 to F-220
except F-92, which is open as `needs-mac` PR #166, and F-148, F-190, F-200,
F-202, F-210 and F-219, the Mac's `config.py` docstring, the golden modules'
`UP` and `SIM` sites, their function and class docstrings, their `C4`,
`PIE`, `RET` and `ERA` sites and their sites from F-204 to F-209 and from
F-215 to F-218, which are still queued; F-77 and F-81 (#134,
#107 relanded linear), the other `needs-mac` packages, have merged.
`HOLIDAY.md` is the record. Pins: routes
52 (`tests/test_v11_degradation.py`), job kinds 12
(`tests/test_v12_w1_degradation.py`), `Config` 62
(`tests/test_v13_degradation.py`); beside them, the holiday's two allowlist
rails: every noqa mark's reason (`tests/test_noqa_reasons.py`, F-69), which
since F-78 reads every code but `E402` and an import line's `F401`; and test
names as sentences (`tests/test_test_names.py`, F-73), whose allowlist is
empty since F-76. Two more rails came after: F-87's `tests/test_guide_scripts.py` fails
when a script outside `scripts/archive/` goes unnamed in the GUIDE, and
F-89's `tests/test_pulp_filters.py` fails the suite when PuLP 4 arrives,
naming the migration the four filters defer. Four more hold the docs to
the code: F-96's `tests/test_guide_jobs.py` (every job kind in the GUIDE),
F-97's `tests/test_launchd_tables.py` (every plist's fire times in both
launchd tables), F-99's `frontend/src/kit/guideTabs.test.ts` (every
hub's `?tab=` value in GUIDE §5) and F-100's `tests/test_guide_commands.py`
(every CLI command in GUIDE §8 and the README). Seven more came after:
F-102's `tests/test_guide_routes.py` (every API route in GUIDE §5),
F-103's `tests/test_config_example.py` (every key `load_config` reads in
`config.example.toml`), F-104's `tests/test_readme_config.py` (`Config`'s
defaults in the README's configuration block), F-105's option test in
`tests/test_guide_commands.py` (every CLI option in GUIDE §8), F-106's
`tests/test_readme_modules.py` (every module under `src/gaffer/` in the
README), F-107's `tests/test_doc_paths.py` (every file path the docs name)
and F-108's widened `tests/test_guide_anchors.py` (the README's in-page
links as well as the GUIDE's). Ten more came after: F-110's `tests/test_doc_pins.py` (the pins the docs
quote match the rails that hold them), F-111's `tests/test_guide_switches.py`
(every v20 switch Health lists, named in the GUIDE), F-112's widened
`tests/test_doc_paths.py` (`CLAUDE.md`'s paths as well), F-113's default test
in `tests/test_config_example.py` (every commented default in
`config.example.toml` equals `Config`'s), F-114's `tests/test_guide_mcp.py`
(every tool `gaffer mcp` serves, in GUIDE §8), F-115's command test in
`tests/test_launchd_tables.py` (every plist's `gaffer` command in both
launchd tables), F-116's `tests/test_frontend_paths.py` (every `/api/` path
the frontend fetches is one the server serves), F-117's
`tests/test_guide_data_files.py` (every data file the code spells, in GUIDE §9),
F-118's `tests/test_readme_frontend.py` (the frontend's directories and hubs
in the README) and F-119's `tests/test_ci_gates.py` (CI runs every gate line
`CLAUDE.md` names). Six more came after: F-121's
`tests/test_schema_sentences.py` (every field of every wire model carries
a sentence), F-123's `tests/test_holiday_cites.py` (every holiday id the
docs cite is a box in `HOLIDAY.md`), F-124's
`tests/test_data_gated_tables.py` (the ROADMAP's and GUIDE §12.2's data-gated
tables hold the same rows), F-125's rule test in
`tests/test_guide_readings.py` (every reading script with a verdict holds
its pass rule in its docstring), F-126's widened `tests/test_doc_paths.py`
(the v20 spec's and `CONVENTIONS.md`'s paths as well) and F-127's widened
scan in `frontend/src/kit/tokens.test.ts` (`frontend/src/main.tsx`,
`frontend/index.html` and `frontend/vitest.setup.ts` as well). Six more
came after those: F-129's `tests/test_roadmap_specs.py` (every spec and plan
under `docs/superpowers/` is named in this file), F-130's
`frontend/src/kit/shotsTabs.test.ts` (`shots.sh` shoots every `?tab=` value
the four tabbed hubs accept), F-131's `tests/test_claude_commands.py`
(`CLAUDE.md`'s Commands block names real commands, npm scripts and
markers), F-132's `--strict-markers` with `tests/test_pytest_markers.py`
(an unregistered marker fails collection), F-133's
`tests/test_guide_skips.py` (GUIDE §10 names every test that skips without
local data) and F-134's widened `tests/test_holiday_cites.py` (`CLAUDE.md`
and `CONVENTIONS.md` as well). Seven more followed: F-136's
`tests/test_ruff_target.py` (ruff's `target-version` and `.python-version`
name the `requires-python` floor), F-137's `tests/test_guide_sections.py`
(every GUIDE section the docs cite by `§` is a heading), F-138's
`tests/test_tracked_secrets.py` (no tracked file assigns a key-shaped value
to `api_key`, and the machine-local files stay untracked), F-139's
`tests/test_holiday_shape.py` (`HOLIDAY.md`'s ids run without a gap and its
dependencies name earlier boxes), F-140's `tests/test_guide_history.py`
(GUIDE §11 opens a paragraph for every cycle "Shipped" lists), F-141's
`tests/test_guide_timeouts.py` (GUIDE §13 quotes the job kinds' reap
timeouts) and F-142's token rail in `frontend/src/kit/tokens.test.ts`
(every `--color-*` token `theme.css` defines is read somewhere). F-144 to
F-151 added seven more: F-144's and F-146's rails in `tokens.test.ts`
(every `kit/` export is read outside its file; every `onClick` has a
keyboard path), F-145's `tests/test_spec_gates.py` (every spec dated from
v7b on names its gate), F-147's `tests/test_module_docstrings.py` (every
module under `src/gaffer/` opens with a docstring, `config.py` allowlisted
until F-148; since F-170 a second tree, every `tests/test_*.py`, its own
allowlist down to the orchestrator-only `test_odds.py` and
`test_web_jobs.py` since F-171), F-149's `tests/test_code_cycle_cites.py` (every cycle a code
comment cites is shipped or named by a spec), F-150's
`tests/test_ci_versions.py` (CI's Python and Node versions each read one
pinned file) and F-151's `tests/test_doc_commands.py` (every `gaffer`
command the docs name exists). F-153 to F-162 added six more: F-153's
`frontend/src/kit/coverage.test.ts` (every `kit/`, `api/` and, since
F-155, `hubs/` module has a test of the same stem), F-156's, F-159's and
F-160's rails in `tokens.test.ts` (no hub imports another hub's files,
the crossings down from three to one allowlisted, `WhatIfTab` to
`LadderCard`; every `data-testid` is read by a test; every `hubs/` and
`api/` export is read outside its file), F-157's
`tests/test_route_models.py` (every API route declares its wire type, one
route allowlisted) and F-162's `tests/test_npm_scripts.py` (every npm
script is named by a doc, CI or another script). F-158 closed v11's
one-gameweek blank chart with a dot, and F-161 folded sixteen recharts
mocks into one shim, `frontend/src/kit/rechartsShim.ts`. F-164 gave `models/modes.py`
and `optimize/formation.py`, the last two modules no test named, tests
of their own, and F-165's `tests/test_module_coverage.py` keeps it so
(every module under `src/gaffer/` outside `web/routers/` is named by a
test, the allowlist empty). F-173 to F-180 added two rails and grew five:
F-173 put `bash -n frontend/scripts/shots.sh` in CI beside
`replay_pair.sh`'s, and F-175's `tests/test_shell_syntax.py` parses every
live bash script in the inner loop too; `tests/test_module_coverage.py`
gained a second tree, every live script named by a test (F-174, its
allowlist emptied and deleted by F-175's tests for `eval_milestone.py`,
`v7b_legacy_minutes.py` and the bash scripts); `tests/test_roadmap_specs.py` reads the research
documents too (F-176), `tests/test_holiday_cites.py` every holiday id the
code cites (F-177) and `tests/test_code_cycle_cites.py` the cycles
`tests/` and `frontend/src/` cite (F-178); F-179's
`tests/test_guide_rails.py` holds GUIDE §10 to every doc rail; and
`tests/test_guide_scripts.py` checks the archive's README both ways (F-180).
F-182 to F-194 added three rails and grew four: two dependency rails hold
what is declared to what is imported, both ways, `tests/test_dependencies.py`
for `pyproject.toml` (F-182) and `frontend/src/kit/dependencies.test.ts` for
`package.json` (F-183); warnings are errors, `filterwarnings` opening with
`error` and every ignore naming its message, category and reason, railed in
`tests/test_pytest_markers.py` (F-184); vitest's console guard,
`frontend/src/kit/consoleGuard.ts`, fails a test that prints anything its
allowlist does not expect (F-185), and F-186's `act` fixes and F-187's
router future flags emptied that allowlist; ruff selects the `UP` (F-188) and `SIM` (F-189) families,
the golden modules' sites ignored until the Mac's F-190 and the
orchestrator-only files' for good, each asserted in
`tests/test_ruff_target.py`; every CLI command is invoked by a test beyond
`--help`, by rail in `tests/test_guide_commands.py` (F-191, its allowlist
emptied by F-192); and every public function under `src/gaffer/` has a
docstring, the function tree in `tests/test_module_docstrings.py` (F-193),
whose allowlist F-194 cut to the golden and orchestrator-only files.
F-196 to F-201 grew three: the same rail's class tree holds every public
class under `src/gaffer/` to a docstring (F-196), its `CLASSES_ALLOWED`
cut by F-197 and F-198 to the golden and orchestrator-only files, F-198's
107 schema sentences carried into `frontend/src/types.generated.ts` as
JSDoc; its scripts tree does the same for every public function under
`scripts/` (F-199), `SCRIPTS_FUNCTIONS_ALLOWED` holding only the
orchestrator-only `s2_replay.py`; and ruff selects the `C4`, `PIE`, `RET`
and `ERA` families (F-201), asserted in `tests/test_ruff_target.py`, the
golden modules' sites ignored until the Mac's F-202.
F-204 to F-213 turned thirteen more ruff families on, each asserted in
`tests/test_ruff_target.py` and the golden modules' sites ignored until
the Mac's F-210: `BLE` and `RUF100` (F-204), `PT` (F-205), `PERF`, `FURB`
and `PYI` (F-206), `PLW`, `PLC` and `PLE` (F-207), `N` (F-208) and `ISC`,
`Q` and `TC` (F-209). Two codes are ruled out with their reasons in
`pyproject.toml`: `PT018`, because a composite `assert a and b` reads as
one sentence in these tests and splitting 656 of them names no new
failure, and `PLC0415`, because a heavy import sits in the function that
needs it so `gaffer --help` and the web app start without the model stack.
Two frontend rails came with them: `frontend/src/eslint-config.test.ts`
keeps every rule in `eslint.config.js` off `warn` (F-211, which retired
the v18f `set-state-in-effect` override), and
`frontend/src/tsconfig.test.ts` keeps seven strictness flags on beyond
`strict` (F-212's five, F-213's `exactOptionalPropertyTypes` and
`noPropertyAccessFromIndexSignature`).
F-215 to F-217 turned five more ruff families on and F-218 struck
`RUF046` from `ignore`, asserted the same way and the golden modules'
sites ignored until the Mac's F-219: `PTH`, `DTZ` and `LOG` (F-215),
`TRY` (F-216) and `RUF` (F-217). Four more codes are ruled out with their reasons
in `pyproject.toml`: `TRY003`, because a message built in the `raise` call
is the repo's idiom and a class per message would be 276 classes that say
nothing new, and `RUF001` to `RUF003`, because the dashes, arrows and
multiplication signs they flag are the house prose `CLAUDE.md` asks for.
`RUF046`'s ruling: `round()` on a numpy scalar returns a numpy float, so
an `int(round(...))` whose operand can be one keeps its cast under a
reasoned noqa; F-218 found all seven operands plain Python floats and
needed none. F-220 turned on typescript-eslint's shipped `strict` set
after `recommended`, asserted in `frontend/src/eslint-config.test.ts`,
and fixed its 77 sites (the `!` assertions checked, `kit/defined.ts` for
the tests with more than three, three `delete`s rebuilt as filtered
copies).

**The v19 programme is complete** (design
`specs/2026-09-15-v19-programme-design.md`, approved with its eleven
rulings on 2026-09-15; plan `plans/2026-09-15-v19-programme.md`; tracker
`plans/2026-09-15-v19-tracker.md`; research
`research/2026-09-15-v19-research-frontend.md`,
`research/2026-09-15-v19-research-backend.md` and
`research/2026-09-15-v19-research-product.md`). Eight
sub-cycles aimed at the site's surface and the weekly loop, the model's
replay-free half and code health, none changing a served number; the
replay-gated model arms are costed in the design's §4 and deferred to
v20. v19a (the week's clock and health) `8354a21`, v19b (the loop closed)
`4927a15`, v19c (the phone) `dc7cd6f`, v19d (This Week, readable)
`f2d61d3`, v19e (compare and act) `d9881d9`, v19f (the question box)
`58f5960`, v19g (the model's free half) `508025e` and v19h (code health
and the docs) `9e28f71` are merged, all 2026-09-16; the ledger is in the v19
block below. Suite 4581 Python + 1201 frontend; pins routes 52 / job
kinds 12 / `Config` 62. Next: the model cycle, v20 — the `e_gc`/`p_cs`
clip against v19g's band rail, the price reading banked minutes before the
solve, the bonus head, and the replay-gated arms costed in the design's
§4 — after the Thursday 18:00 run's price line is read into v19b's spec.

**The v18 polish programme is complete** (design
`specs/2026-09-12-v18-polish-design.md`, plan
`plans/2026-09-12-v18-polish-programme.md`, tracker
`plans/2026-09-12-v18-tracker.md`), eight sub-cycles that change no number
the advice serves. v18a (the gate), v18b (the advice path), v18c
(measurement), v18d (the core out of the web layer), v18e (the loader),
v18f (the surface), v18g (the suite) and v18h (the docs) are merged; the
ledger is in the v18 block below. Golden 58 passed, 0 skipped at v18g;
suite 4509 Python + 1098 frontend; pins routes 51 / job kinds 12 / `Config`
fields 62, unmoved since v17e. The three decisions of ruling 12 (2026-09-12):
the 31 merged branches were deleted before v18a; the model cycle follows
v18; the security incident stays with the user, still undecided. Next: the
model cycle (candidates 11–13 below), after the user re-runs
`scripts/install_automation.sh` (see the install box).

v16 — restraint and the brief — is **merged** (`main` `9f5be20`; ff-merge
of `v16-restraint`), on top of v15's leagues (`ed3e8fe`). The ladder's
restraint walk chooses the rung the advice serves under `[optimizer]
hit_bar`; a deviation note per gameweek joins the Review ledger with a
by-reason tally; a grounded, mechanically checked LLM brief replaces the
template digest on This Week. Gated on the 2024-25 replay (mean 1835 vs raw 1844 inside a 48-point spread, hits 5 vs 15), a
real brief the user read, and four screenshots in both themes. Suite 4266
Python + 910 frontend, pins routes 51 / job kinds 12 / `Config` fields 59.
**The v17 deepening programme is complete.** All eight sub-cycles are merged,
in order, each gated before it ran and each a no-op on the numbers the advice
serves: v17a `400c2f5`, v17b `b1b3b7e`, v17c `ee02520`, v17d `c6b049f`,
v17e `0f1a934` (`Config` pin 59 → 62), v17f `0e5d838`, v17g `0efa90b`, and
v17h (This Week's data fetched once; one job hook) at `339f5d1`. Final suite
**4425 Python + 986 frontend**, pins routes 51 / job kinds 12 / `Config`
fields 62 — unmoved since v17e. The programme's ledger is in the v17 block
below.
**Security incident, open:** the odds API key's value reached a committed
plan document (`dd47c0a`) via a forked plan-writing subagent and was pushed
to the public remote with the merge; removed at the tip (`8fddb0b`), history
rewrite + force-push and key rotation put to the user (still open at
v18h, 2026-09-14). Of the 2026-09-04 review's eight ranked items, v18c
closed 2 (the calibration season default), 6 (the two counterfactual
captions) and 8 (the fitted blend sentence) and banked the pre-blend
column item 5 asked for; 1 is the install box; 3, 4 and 7 are the model
cycle, listed as candidates 11–13.

## Open

### Install the two v12 launchd jobs

- [ ] `./scripts/install_automation.sh` — `launchctl list | grep com.gaffer` showed **7 of 9** loaded on 2026-09-03 (`backup` and `core-insights` never installed), **9 of 9** on 2026-09-08, and **2 of 9** on 2026-09-14 (v18h: only `backup` and `core-insights` are loaded; the seven older jobs are not). The user's to run; the agent does not touch launchd
- [ ] §6 informational replay — 2-hit cap vs none, K=3 (carried from v16; the plist note it depended on closed with v17d)

### Live spot-checks — the user's, on the dev server

The checks no test can do. None of v12's have been ticked; W5's gate
deferred its manual six-hub pass here and says so. Row-by-row lists:
W1 spec §2 "Live spot-checks", W3 spec "W3 live spot-checks", W5 spec "W5
live spot-checks" (`specs/2026-09-01-gaffer-v12-program-design.md`); W4 had
no list in its spec, so its rows are here.

- [ ] **W5** the `?tab=` walk through Planning, Players, League and Model (lands on the tab; Back leaves the hub); a Settings save with `md5 config.toml` before and after (identical; `config.local.toml` gains one key); a watchlist note surviving an explorer star; `captain_note` rendered only when the tilt moved the armband; `gen_types.py` producing a diff the two tests catch
- [ ] **W4** League → Field names `eo_gw` as the previous gameweek and shows `P(green arrow)` with its two caveats and two named empty states beneath; Model → Health carries one row per Core-Insights table with its season and stamp; a `data/set_pieces.toml` entry shows the "manual" badge on the row and in the explain panel, including on a demoted teammate
- [ ] **W3** "Try these changes" lands sells under *Must sell*; a must-sell on an unowned player is refused inline; Plan A/B/C strip present only with alternatives banked; every chip bar reads θ or `flat` and "Wildcard now" names the same bar; **no** WC+BB row on today's list; the report's captain table reads `P(10+ pts)` with em dashes for unbanded candidates
- [ ] **W1** the "as of" strip once per hub with "never" in grey for a missing source; `--lan` token: QR phone can write, bare-URL phone gets the 403 sentence; Health shows pool sizes, last backup, no red banner, and a `top_n` edit shows without restart; `gaffer mcp` answers two questions under Claude Code; `gaffer tidy` names its files, `gaffer backup` writes ~16 MB

### Data-gated — built, tested, rendered as a named empty state

Nine rows. The box for each lives in its cycle block (W2, W3, W4, W5 below).

| Row | Unblocks when | Expected |
|---|---|---|
| W2 §3.1 flag latency | 14 snapshot days + one graded covered GW (4 banked, 08-30 → 09-02) | ~2026-09-13 — past due at v18h, unread; read with `gaffer evaluate --flag-latency`, printed as a `FLAG_LATENCY` line by `scripts/evaluate_lines.py` (holiday F-46) |
| W2 §3.2 presser grading | a `data_checked` GW with verdicts banked before its deadline (GW2 had none) | **met** (GW3 graded, v18c) |
| W2 §3.3 EO trend | a second GW in `field_eo_log.parquet` | **met** (GW3's scrape) |
| W3 §4.5 WC+BB pair row | a `[dgw]` entry in `data/chip_scenarios.toml` — only written from a real double | first announced rearrangement |
| W4 §5.3 `P(top-10k)` | ~~a top-10k weekly threshold series~~ banked since holiday F-4 and read since F-6; needs two banked gameweeks | done (holiday F-6); the projection rule is backtested by `scripts/top10k_projection.py` (holiday F-35) |
| W4 §5.3 overall-rank change | 5 graded GWs with both `my_points` and `overall_rank` (2 of 5 on 2026-09-14, GW2 and GW3: GW1's rank is null; `docs/GUIDE.md` §12.2) | ~GW6; GW1's null is filled by `scripts/backfill_overall_rank.py` (holiday F-33, dry run by default) |
| W4 §5.1 Elo 2026-27 | the publisher fills the `elo` column | **met** (`docs/GUIDE.md` §12.2: `data/core_insights/2026-27/elo.parquet` has rows) |
| W5 §6.5 price-timing line shows a number | `price_timing` on (default) **and** a price log long enough for a row per owned player | ~2 weeks of the 23:15 job; whether the term charged is read per Thursday run by `scripts/v20d_runs.py` (holiday F-16) |
| W5 §6.4 Review row names its snapshot | the first GW graded after the W5 merge; earlier rows stay `null` | **met** (GW3's review row) |

Accruing verdicts, not boxes: `gaffer evaluate --news-shadow` after each
`data_checked` GW (GW2: flags ahead — one draw, CONVENTIONS §5); the presser
classifier's serving decision, after the presser-grading row has a few
gameweeks.

### One experiment

- [x] **K ≥ 5 role-on-vs-off replay** (ten if time). **Ran 2026-10-13 at K = 5 (v20a, spec §6.1): `role` stays** — on `[1834, 1911, 1903, 1800, 1796]` vs off `[1848, 1873, 1866, 1862, 1841]`, paired off − on mean +9.2 inside 2·SE = 41.1; closed, no served number moves. W4's post-hoc K=3 with `role` on read `[1813, 1847, 1846]` vs `[1798, 1917, 1872]`, mean −27, inside the spread; the flip stands under its pre-registered read. Negative beyond its own spread withdraws the arm. `scripts/replay_pair.sh`, off-side = a branch with `ROLE_FEATURES` out of `MINUTES_FEATURES` (`models/train.py`), `data/core_insights/` state named (CONVENTIONS §1). ~1 h per three seeds a side

### Residuals carried out of v12 (recorded, not fixed)

The full list with reasons is `docs/GUIDE.md` §12.4; the per-cycle blocks
below hold the originals. Headlines: the trace's price line and switch are
read in the present tense (freezing them needs `advise.py`); the trace does
not attribute squad-side terms; Plan B/C not re-scored under Plan A's
coefficients; the free hit excludes horizon effects; `overall_rank` and
`projection_snapshot` fill forward only; ~~`reports/projections/`
unpruned~~ (closed by holiday F-2: `tidy` sweeps a graded week's superseded
snapshots; the API snapshots are a corpus, v19h §1); ~~the web re-run button does not
bank a price reading first~~ (closed by holiday F-3: banked since v19b, and
the bank now clears the cached price-fall table); the chip pair's Try-it card has no What-If
arm (written out in `docs/superpowers/specs/2026-10-14-whatif-chip-arm-design.md`,
holiday F-36 and F-50; Anu applies it as
a `needs-mac` package); `density_pub_7d` built on both seams and fed to no
head (its head half is `scripts/density_head.py`, holiday F-32, the Mac's to
run; the replay half waits on a pass). Closed by
v19: the ledger's season key and `starred_at` (v19h), `threshold_source`
rendered (v19g), the schema field sentences (v19h).

## Candidates for the next spec (not planned, not committed)

From the 2026-09-01 research
(`research/2026-09-01-polish-and-improvement-research.md`), items v12 did
not take, in its ranking. Detail in `docs/GUIDE.md` §12.5. The survey before
it is `research/2026-08-25-improvement-research.md`.

1. **C1 news-layer ablation vs the plain FPL flag** — the research's most important experiment; GW2's news-shadow reading points the same way. Both halves pre-registered (buckets + K ≥ 5 replay)
2. ~~The K ≥ 5 role replay above~~ (ran 2026-10-13, v20a: `role` stays; the minutes model ships as it is)
3. ~~A top-10k weekly score-threshold scrape~~ (holiday F-4: banked daily by the snapshot job into `data/live/top_threshold_log.parquet`); and the `P(top-10k)` row reads it (holiday F-6: the last banked threshold plus the mean weekly rise, against my banked total plus the simulated week)
4. C2 `p_play` top-bin recalibration (0.936 predicted vs 0.912 observed, n=1519)
5. C3 home/away rolling splits
6. B1's second half — a "days since status last changed" `p_play` feature off the availability log, after the flag-latency report has shown the signal
7. Housekeeping from the residuals, what v19 left: ~~`tidy` for projections~~ (holiday F-2; the API snapshots are a corpus), the chip-pair What-If arm (`docs/superpowers/specs/2026-10-14-whatif-chip-arm-design.md`, holiday F-36 and F-50), ~~the web button banking prices~~ (holiday F-3)
8. B8 FotMob xG fallback — only if Understat goes down
9. **A blended league stance** (v15 deferred): per-league λ and cover tables merged by weight. Chasing in one league and defending in another largely cancel, so it needs a replay to justify before it touches protected solver code
10. ~~The in-app chat~~ (shipped as v19f's question box) — v16 deferred it, gated on a few briefs read: a question box on This Week over the same facts document the brief reads, the same no-tools command, the same truth check on every answer
11. **The bonus head sees goals** (09-04 review item 3, `research/2026-09-04-current-state-review.md`): feed `e_goals`, `e_assists` and `position` to the bonus model — the review's clearest structural defect. The model cycle's first arm; replay-gated
12. **Bound `e_gc_model`** (item 4): a Dixon-Coles sanity floor so 0.035 expected goals conceded cannot be served. Replay-gated; v19g pre-registered the band (`p_cs` 0.02–0.85, `e_gc` 0.15–4.0) as a strict xfail rail, so the clip is measured by removing the mark
13. ~~A GKP calibration delta~~ — closed by accrual and pinned in v19g (four keys, the floor named on Health); it reopened as counts drifted, for forwards too, and the calibration floor block under Shipped closed it
14. **Bank the price reading minutes before the solve** (v19g's price-timing reading): a midday solve reads a log dated the night before, so the term charges nothing or reads unknown; the Thursday 18:00 run is the first that can show a charge

The model cycle (11–13, plus the news ablation, C1; the role replay above is closed)
follows v18 by the user's ruling of 2026-09-12; each arm moves a served
number and needs its own gate.

### The v19 programme — the surface and the week (planned 2026-09-15; **complete**, all eight merged 2026-09-16)

| Sub-cycle | Merged | Date | Python | Frontend | Note |
|---|---|---|---|---|---|
| v19a — the week's clock and health | `8354a21` | 2026-09-16 | 4531 | 1114 | ruling 5 corrected to a schedule change; strip pairs compared below the strip |
| v19b — the loop closed | `4927a15` | 2026-09-16 | 4535 | 1135 | the chip pair's arm not taken; the real-run line waits on Thursday's job |
| v19c — the phone | `dc7cd6f` | 2026-09-16 | 4535 | 1149 | StackedRows beside the hand tables, not DataTable; desktop pairs identical |
| v19d — This Week, readable | `f2d61d3` | 2026-09-16 | 4538 | 1172 | the what-if tab shares the ladder card; reports/ mounted, pin untouched |
| v19e — compare and act | `d9881d9` | 2026-09-16 | 4542 | 1184 | ruling 2 amended: the diff path existed, pin stays 51; must-sell is force_out |
| v19f — the question box | `58f5960` | 2026-09-16 | 4554 | 1189 | route pin 51 → 52 in its own commit; three real answers, 0 offences; answers session-only |
| v19g — the model's free half | `508025e` | 2026-09-16 | 4569 | 1200 | the band rail: market-backed rows held, all rows strict xfail until v20's clip; two readings, nothing moved |
| v19h — code health and the docs | `9e28f71` | 2026-09-16 | 4581 | 1201 | ruling 6 amended, `field_sample` stays; Live stays raw; no snapshot tidy; warnings pinned at zero; 1,024 field sentences |

### The v18 polish programme (planned 2026-09-12; **complete**, all eight merged 2026-09-12 → 14)

The 2026-09-12 final review
(`docs/superpowers/research/2026-09-12-final-review.md`) found the golden
gate skipping, three faults on the advice path, measurement that had never
run, the core reaching into the web layer, a loader half-finished, a
surface with no keyboard path, a suite with fourteen homes for one number
and docs three cycles stale. `specs/2026-09-12-v18-polish-design.md` (twelve
rulings) and `plans/2026-09-12-v18-polish-programme.md` sequence the
answers as v18a–v18h; `plans/2026-09-12-v18-tracker.md` is the checklist
each chat updated on merge. No sub-cycle changes a number the advice
serves; the golden board (58 passed, 0 skipped) is the proof, run at every
backend merge.

**The ledger.** Transcribed from the tracker at v18h.

| Sub-cycle | Branch | Merged | Python | Frontend | What changed |
|---|---|---|---|---|---|
| v18a | `v18a-gate` | `20185aa` 09-12 | 4427 | 986 | the golden re-recorded; a stale board skips loudly; `CLAUDE.md` corrected |
| v18b | `v18b-advice-path` | `f662d6d` 09-12 | 4445 | 986 | the ladder catch narrowed, the solver recorded, the build path told not read, the `NameError` |
| v18c | `v18c-measurement` | `dfb0984` 09-12 | 4458 | 988 | calibration grades GW2/GW3, health filled, `e_goals_model` banked, captions |
| v18d | `v18d-layering` | `b94fbc4` 09-14 | 4496 | 988 | the core out of the web layer; import graph acyclic; seven lazy imports gone |
| v18e | `v18e-loader` | `b1867b9` 09-14 | 4496 | 1058 | every read through `usePageData`; `Loaded`'s five states; the error boundary; 422 is empty |
| v18f | `v18f-surface` | `bf84d7c` 09-14 | 4496 | 1098 | six cuts, Radix dialogs, `Th`, lazy routes, ESLint, `npm run check` |
| v18g | `v18g-suite` | `bc02faf` 09-14 | 4509 | 1098 | ruff committed, one home for the job-kind pin, seam order as behaviour, the caches fixture, `slow`, a clone-runnable suite |
| v18h | `v18h-docs` | `1f5afaa` 09-14 | 4509 | 1098 | `CLAUDE.md`, GUIDE, README, ROADMAP and three specs true as of today |

Pins routes 51 / job kinds 12 / `Config` fields 62 throughout. Rulings
taken on the way: rail 1 exempts `cli.py` and `mcp_server.py` whole (v18d);
a `GafferError` is a 422 and the loader treats it as empty (v18e);
`set-state-in-effect` is `warn` (v18f); seventeen job-kind homes, not
fourteen, and typer's builders as immutable calls (v18g).
v18h, which has no block of its own: spec `2026-09-14-v18h-docs-design.md`.

### The v17 deepening programme (planned 2026-09-07; **complete**, all eight merged 2026-09-07 → 09)

The 2026-09-07 architecture review
(`docs/superpowers/research/2026-09-07-architecture-review.html`) found seven
shallow modules; `docs/superpowers/plans/2026-09-07-v17-deepening-programme.md`
sequences them as v17a–v17h behind a golden board (v17c) that proves each
refactor changes no number, and
`docs/superpowers/plans/2026-09-07-v17-tracker.md` is the checklist each
chat updates on merge. Order: types command, restraint prose on the server,
golden board, weekly pipeline, config in force, the served plan, pure
build_advice, the This Week loader. All eight are shipped (below).

**The ledger.** Each row is one chat: research already done, a spec whose gate
was written before anything ran, a plan, subagent implementers with a spec
review and a code review between tasks, the gate run by the orchestrator,
then ff-merge, push and the security ritual.

| Sub-cycle | Card | Merged | Python | Frontend | What deepened |
|---|---|---|---|---|---|
| v17a — the wire types, one command | #c6 | `400c2f5` | 4271 | 910 | `npm run types` and `--check` from one `OPTIONS`; the twelve-line block in `CLAUDE.md` became one |
| v17b — restraint narrated once | #c2 | `b1b3b7e` | 4288 | 923 | the server owns the prose: every rung carries its `label`, every step its `line`; two TS `rungLabel`s and a `hits * 4` literal deleted |
| v17c — the golden board harness | new | `ee02520` | 4317 | 923 | a recorded client and a pinned board, so v17d–v17g could each prove they moved no number |
| v17d — one weekly pipeline module | #c4 | `c6b049f` | 4329 | 923 | `pipeline.weekly_run` is the one weekly path; the router stopped holding a job body |
| v17e — the config in force | #c5 | `0f1a934` | 4360 | 925 | `config_in_force()` is the single cached view; five back-door readers collapsed; `Config` 59 → **62** |
| v17f — the served plan, owned once | #c1 | `0e5d838` | 4369 | 926 | frozen `ServedPlan` whose field names *are* the advice JSON's keys; `advice.json` spelled only in `artifacts.py` |
| v17g — `build_advice` as a pure module | #c3 | `0efa90b` | 4425* | 926 | `gather_inputs` then `build_advice`; 35 `inspect.getsource` pins became 0; the golden replays with no `models/` on the machine |
| v17h — This Week fetched once; one job hook | #c7 | `339f5d1` | 4425 | 986 | one in-flight request per URL across cards and hubs; 17 GETs → 14; two job hooks became one |

\* the v17g row long recorded 4386; `pytest --collect-only -q` reports 4425
and nothing deselects by default, so that figure under-recorded. v17h changed
no Python, so both rows are the same number.

**What the programme was for, and whether it worked.** The rule was that no
sub-cycle may change a number the advice serves, and none did: v17d–v17g were
each gated on the golden board being byte-identical and not re-recorded, and
v17h on twelve screenshot pairs. What changed is where things live. The
biggest single win is not in the table: `run_advise` was a 659-line body whose
only end-to-end exercise anywhere in the suite was the golden, tested by
string-matching its own source in thirteen files; it is now a 31-line
composition of two testable halves, and a miswired call fails on a Tuesday
instead of a Thursday.

**Four lessons worth carrying out of it.** *Mutation-test a new rail* — v17g
wrote one that was reviewed, looked right and could not fire; every cycle
after it planted a fault before trusting a test, and v17h found four rails
that proved nothing that way. *A "no diff" needs a same-code control* — v17b
learned it on live EP noise, v17h met it again as a warm league-sim cache and
answered it the same way, by re-shooting the control second. *`except
Exception` around a subsystem hides wiring errors* — v17g's ladder swallowed a
`TypeError` and reported it as a bench swap. And *a shallow module's cost is
usually the thing you cannot test*, not the lines: every card of the seven was
found by asking what a test would have to fake.

## Shipped

### The calibration floor (gate passed 2026-12-22)
`MIN_ROWS` in `src/gaffer/models/calibrate.py` goes from 200 to 100. Ten
gameweeks hold about 200 goalkeepers and 160 to 230 forwards, so the old floor
dropped their correction in about half of all retrains while defenders and
midfielders kept about +0.9. Head half: forwards' bias +0.954 to +0.464 and
RMSE 3.643 to 3.576 over 329 rows. Replay half, K = 5: +16.6, SE 17.2, which
is no harm and not a gain. Takes effect at the next `gaffer train`. No pin
moved. Driver `scripts/cal_floor.py`.
Spec `2026-12-22-calibration-floor-design.md`.

### v19h — code health and the docs (done, merged `9e28f71` 2026-09-16)
`starred_at` written once and preserved on the watchlist, the column
"starred" or "noted"; the ledger keyed by season (`review._ledger_season`,
readers see the season in force, legacy rows rewritten on the next
append); every BLE001 in `digest`, `ladder` and `cli` with its reason and
two narrowed to `(OSError, ValueError)`, a rule now kept under `src/` and
`scripts/` by holiday F-69's rail (`tests/test_noqa_reasons.py`, whose
`ALLOWED` names the six golden or orchestrator-only files still owed one); `tidy`'s scope paragraph; 1,024 of
1,031 schema fields with a sentence, in three sonnet commits, carried into
the generated types; `PitchView` gone; `QualityTab` 546 → 65 lines over
eight files, pixel-identical; `useJob`'s one probe effect, both
`eslint-disable` lines gone; the eight `set-state-in-effect` warnings
closed and `--max-warnings 0` in `npm run check`; `types.ts` audited, two
review unions derived from `ReviewLane`. Four rulings (spec §1):
`field_sample` stays, pin 62; Live off `usePageData`; no snapshot tidy;
BLE001 narrows only where evident. Gate: full suite 4581 + 1 xfail in
21:24 with the golden's 62, ruff clean, `npm run check` 1201 at zero
warnings, eighteen pairs identical (Health's age column ticked a hundredth
of an hour). Pins 52 / 12 / 62. Spec `2026-09-16-v19h-health-design.md`.

### v19g — the model's free half (done, merged `508025e` 2026-09-16)
`CalibrationHealth` and `TeamModelHealth` on `/api/health` (the loader
imported inside the function; the components reduced on `team_code, gw,
opp_code`; never raising); two lines on Model → Health; the chip bar's
`threshold_source` captioned on Planning → Chips; the v19 rail
(`tests/test_v19_degradation.py`): four calibration keys on a synthetic
fit, `missing` names the position under the floor, market-backed
club-fixtures inside `p_cs` [0.02, 0.85] / `e_gc` [0.15, 4.0], every
served row a strict `xfail` that flips when the clip lands. Readings: the
flag-latency report (34 of 35 flags held; nothing to change) and the
price-timing line (0.0 or unknown from a midday solve; v20 banks the
reading minutes before the solve). Gate: inner loop 4421 + 1 xfail, ruff
clean, golden 62/0 in 18:11, `npm run check` 1200 with the same eight
warnings, five default pairs identical, This Week's one-line difference a
live-odds flicker shown by two same-code controls, Health and Chips
approved. A GW5 advise ran at 16:59 from the UI left on port 8927, not
from the gate; reported. Pins 52 / 12 / 62.
Spec `2026-09-16-v19g-model-free-design.md`.

### v19f — the question box (done, merged `58f5960` 2026-09-16)
`brief.check_question` (500 characters), `build_question_prompt` (the
facts first, the question fenced after them and named as a question, not
instructions), `answer_question` (the brief's command, `check_brief` on
the answer; a failed command is an offence, not an exception; one log
line, nothing on disk); `POST /api/ask` as an anonymous `JobRegistry`
job, 202 / 422 / 429, `web/jobs.py` untouched; `AskRequest`/`AskAnswer`;
`this-week/QuestionBox` at the foot of `BriefCard`, the last three
answers of the session, a struck-through answer with its offence lines
when the check fails. Gate: inner loop 4406, ruff clean, golden 62/0 in
18:14, `npm run check` 1189 with the same eight warnings, fetch rails
untouched, twelve desktop pairs identical (the box sits below the shot
height; a tall crop approved), three real answers with 0 offences. Pins
52 / 12 / 62. Spec `2026-09-16-v19f-ask-design.md`.

### v19e — compare and act (done, merged `d9881d9` 2026-09-16)
`/api/advice/diff?a=&b=` (the newest plan of each gameweek, `gw_from`/
`gw_to` set; the one-parameter strip unchanged; four tests; pin 51);
`this-week/AdviceDiffRows` extracted from `WhyPanel` with no markup
change; the History tab's Compare card (two selects, the two newest by
default); the moves card's since-line; row menus on `SquadTable` and over
`SquadPitch`'s tiles (lock, ban, `force_out`) navigating to
`/planning?tab=whatif` with `location.state.whatif`, read once by
`Planning`. Gate: inner loop 4394 (one flake, passed twice after), ruff
clean, golden 62/0 in 18:18, `npm run check` 1184, rails +2 declared, five
desktop pairs identical, This Week approved at 1400 and 375. Pins
51 / 12 / 62. Spec `2026-09-16-v19e-compare-design.md`.

### v19d — This Week, readable (done, merged `f2d61d3` 2026-09-16)
`this-week/ContextStrip` (sticky, `Countdown short`, six anchors onto
`Card id`s); the board's `board-try-note` once, the hits clause appended
when any week exceeds three; `kit/Disclosure` with a `storageKey` in
try/catch, wrapping the ladder's paragraph and the board's two gap
paragraphs; Copy on the moves card (clipboard or a `<pre>` fallback, a
toast); the report link to `/reports/gw{gw}-report.html`, served by a
`StaticFiles` mount when `reports/` exists (three tests; not an OpenAPI
path); an `@media print` block pinned by a tokens rule. Gate: inner loop
4390, ruff clean, golden 62/0 in 18:16, `npm run check` 1172, desktop
pairs as named plus the What-If tab (it renders the same ladder card),
phone shot approved. Pins 51 / 12 / 62.
Spec `2026-09-16-v19d-readable-design.md`.

### v19c — the phone (done, merged `dc7cd6f` 2026-09-16)
Six-item tab bar (`ThemeToggle` above the strip; `pb-[calc(0.25rem+env(
safe-area-inset-bottom))]`; `viewport-fit=cover`); `useIsCompact` and an
icon-only rail at 768–1023 (`data-mode="rail"`); `useIsWide` (1441+) lifts
the 1180 cap on Players alone; a skip link in `index.html`, `id="main"`,
`Card level=3` defaulting to h2; `kit/StackedRows` rendered by the
moves, squad, ladder and board under `useIsMobile()`, the `<table>` markup
untouched (§2.1 corrected from `DataTable`, whose desktop mode carries
sort headers and an expand column); `shots.sh` at three widths with the
installed shell build. Rails: six-item bar, rail mode, no `pb-16`, no
table at 375 in the four cards. Gate: `npm run check` 1149, twelve desktop
pairs byte-identical, 36 phone/tablet shots approved. Pins 51 / 12 / 62.
Spec `2026-09-16-v19c-phone-design.md`.

### v19b — the loop closed (done, merged `4927a15` 2026-09-16)
`weekly_run` banks a price reading before the solve through one seam,
`pipeline.bank_price_reading`, stubbed suite-wide in `conftest.py` after a
CLI test reached the live bootstrap and wrote a real row (the fault and
its fix are both on the branch); the moves card's pins line in three
states; pin from a This Week news line (`PinDialog` now in `kit/`); the
cold tree's `EmptyState` starts the solve; `TokenPrompt` inside `Callout`
beneath the LAN refusal sentence, matched on the header's name; the
ticker's 404/422 empty state; the matrix's pre-gameweek fetch removed
(Players rail −1). Not taken: the chip pair's What-If arm
(`WhatIfRequest.chip` is one chip). Gate: inner loop 4387, ruff clean,
golden 62/0 in 18:01, `npm run check` 1135, twelve pairs identical (one
render flake settled by a same-code control); the real-run price line is
pasted into the spec after Thursday's job. Pins 51 / 12 / 62.
Spec `2026-09-15-v19b-loop-design.md`.

### v19a — the week's clock and health (done, merged `8354a21` 2026-09-16)
The countdown on This Week always, the staleness reason in the callout; the
freshness strip's seven rows (prices and the availability snapshot joined)
toned by age over cadence, stale cells linking to Health; `Health.jobs`,
one row per plist read with `plistlib` (schedule sentence, log path from
the redirect, `overdue` at 1.5 × the interval), rendered as a table on
Model → Health; Live's poll stamp and Refresh; the Tuesday debrief's
"GW3 (GW4 finished, not yet graded)" in the section and the headline; the
field plist at 18:30 (ruling 5 corrected: the logic already scraped the
gameweek whose deadline had passed; the 12:30 slot fired before GW4's
13:30). Also restored the README's LLM deny-list string, a v8a rail red
since v18h. Gate: inner loop 4383, ruff clean, golden 58/0 in 18:16,
`npm run check` 1114 with the eight recorded warnings, sixteen screenshot
pairs measured with Pillow (unnamed pages differ only in the strip's
twelve rows). Pins 51 / 12 / 62. Left open: ~~`PLIST_DIR` reads the repo's
plists rather than the installed copies (v19h)~~ (closed: the jobs table,
holiday F-84, PR #111, and `--status`'s next fire, F-85, PR #112, read the
installed copy and say which file they read); ~~the core-insights plist's
`--refresh` inside an XML comment is tolerated by the reader rather than
fixed~~ (fixed at source by holiday F-55, PR #75; the readers keep their
tolerance for installed copies); ~~`shots.sh`'s default shell path names build 1234 while 1243 is
installed (export `CHROME_HEADLESS_SHELL`)~~ (closed: `frontend/scripts/shots.sh`
names `chromium_headless_shell-1243`). Spec `2026-09-15-v19a-clock-design.md`.

### v18g — the suite, one home per rule (done, merged `bc02faf` 2026-09-14)
Ruff committed (`E`, `F`, `B`, `I` at line 100; `B905` ignored with its
reason, `E402`/`E501` per file): one `style:` commit of the auto-fix alone
(335 fixes, 205 files) and one by-hand commit of the 63 left, the sixteen
B023 closures binding their loop names as defaults. The job-kind count
pinned in one file — the v12 W1 meta-rail scans both spellings and found
seventeen homes, not the review's fourteen; each asserts membership now.
The seam order as behaviour over the gather harness (`tests/test_advise_order.py`,
mutation-tested by swapping two lines in `gather_inputs`); the four
verbatim text copies gone. One caches fixture in `conftest` clearing the
seven process-lifetime caches around every test, the ad-hoc clears removed;
the lineup-providers test reads a pinned `Config` (v18b's unattributed
flake). `slow` on the five fit files and five `filterwarnings` by message:
the inner loop `-m "not slow and not golden"` is **4349 tests, 4 warnings,
68 s** (was 4486, 11,032, 191 s). A tracked, trimmed `tests/data/gw2-advice.json`
so `test_report` and `test_chip_sanity` run on a clone; the prose fixture at
three-player XIs (178 → 118 KB); six closed-cycle drivers under
`scripts/archive/`; twelve CLI smoke tests. Gate: all six lines held; golden
58 passed, 0 skipped. Python 4496 → **4509**; frontend 1098 untouched; pins
51 / 12 / 62. Left open: the PuLP 4 migration the filters defer (now
named: `tests/test_pulp_filters.py` fails the suite when PuLP 4 arrives,
holiday F-89, PR #116); ~~the four
singleton warnings~~ (closed at source by holiday F-22, the two off the
golden path, and F-24); `test_advise.py` at 3.4 s is the next slow file.
Spec `2026-09-14-v18g-suite-design.md`.

### v18f — the surface, correct to the hand (done, merged `bf84d7c` 2026-09-14)
Six components cut at their seams as pure moves (`QualityTab` 1060 → 546,
`ChipsTab` 519 → 321, `PlannerBoard` 514 → 468, `League` 483 → 422,
`ComparePanel` 451 → 399, `LadderCard` 411 → 240), the three settings
writers on one `api/useSettingWrite` and the two what-if solves on one
`useWhatIfSubmit`. Both modals on Radix `Dialog` (focus trap and return);
`kit/Th` with `scope` and `aria-sort`, every header scoped; the rung toggle a
button; text equivalents on the tone-only chips; `--color-scrim` and
`--color-on-accent` replacing the two Tailwind palette colours; `Badge` and
`react-tooltip` gone; two hand types replaced by the generated names; the
non-null assertions narrowed; lazy routes so the first paint carries no
recharts; ESLint (flat config, the recommended sets, with
typescript-eslint's shipped `strict` beside them since holiday F-220) and
`npm run check`; `useJob`'s test on fake
timers (13.7 s → 31 ms; suite 14.5 s → 8.4 s) with a spy that fails on an
`act` warning. Ruling: `eslint-plugin-react-hooks` v7's compiler rule
`set-state-in-effect` is `warn` with its reason in the config — eight
effects trip it and each fix is a behaviour change under the pixel gate
(closed: v19h fixed the eight, holiday F-211 retired the override).
Gate: twelve pairs byte-identical against a same-time control; four new
token rules each mutation-tested live; check exit 0 with zero errors; 1058
→ 1098 frontend tests; recharts 0 in both entry chunks. Python 4496
untouched; pins 51 / 12 / 62. Left open: ~~the eight warnings~~ (closed in
v19h, pinned at zero by `--max-warnings 0`); ~~Tailwind's
scanner regenerating the two retired classes from the rail's own patterns~~
(closed: `theme.css` leaves the test files out of the scan, holiday F-88,
PR #115). Spec `2026-09-14-v18f-surface-design.md`.

### v18e — the loader, finished (done, merged `b1867b9` 2026-09-14)
Every artifact read in `hubs/` and `kit/` goes through `usePageData`; the
one raw read left is Live's poll. `PageData` carries `status`; `kit/Loaded`
renders a page's five states in one place — a 500 is an error callout with
Retry, a 404 or 422 the component's own empty state — and an
`ErrorBoundary` around the routes turns a render throw into a message. The
nine components that had rendered a failure as a healthy empty now say
which it was. The Model hub's remount nonces became invalidations; the
watchlist, drafts and the league prefix gained their rows. Ruling made in
the cycle: the cold clone answers 422 (every `GafferError`), not 404, so
`Loaded` treats both as "not there yet". Gate: five fetch rails committed
first as the control (`8db1259`) — no hub asks for more; the Model walk's
`/api/review` 3 → 1, `/api/model/calibration` 2 → 1, Players' watchlist 2
→ 1; twelve screenshot pairs byte-identical against a same-time control
(the first control differed by the clock alone); the nine-row 500/404
table; the grep lists Live alone. Frontend 988 → 1058 (+1 skipped); Python
4496 untouched; pins 51 / 12 / 62. Left open: ~~the Players matrix tab's
double fetch before the gameweek is known; a sentence for `FixtureTicker`'s
cold clone (v18f)~~ (closed in v19b §2.6: `FixtureMatrix` fetches nothing
until the gameweek is known, and the ticker's cold clone is an empty state
rather than an error). Spec `2026-09-14-v18e-loader-design.md`.

### v18d — the core out of the web layer (done, merged `b94fbc4` 2026-09-14)
Nothing under `src/gaffer` outside `web/` imports the web layer except the
two surfaces (`cli.py`, `mcp_server.py`); the top-level import graph is
acyclic; the seven cycle-dodging function-body imports are gone. The fixture
rating lives in `gaffer/difficulty.py` and the ticker route, the identity
tint, `advise` and `ladder` all call it; the brief reads the served plan
instead of the plan route; the refresh job body is `gaffer/refresh.py`.
`predict_components`, `news_availability` and `MODEL_NAMES` moved to
`models/predict.py`, `formation_legal` to `optimize/formation.py`, the chip
bars to `chip_policy`, `snap_date` to a new `clock.py` leaf, the override
store's read half into `artifacts`; `config.invalidate` walks a registry.
`web/coerce.py` replaced six `_fail`s and their number-reading cousins with
every 4xx sentence byte-identical; `journal`, `tracking` and `advise` take
their paths from `artifacts.REPORTS`; `schemas.py` has 29 hub banners.
Three rails in `tests/test_layering.py`, each planted-fault tested and
mutation-tested live. Two rulings: the what-if validators stay in the router
(a core copy would import the schemas) and went public; rail 1 exempts the
two surfaces whole. Gate: golden 58 passed, 0 skipped, three times, fixture
untouched; routes 51; types check silent. Suite 4496 Python (4438 without
the golden), 988 frontend; pins 51 / 12 / 62. Left open: ~~four private
reaches the spec did not name (`_history_stamp`, `_code_of_element`,
`_source_of`, `_cached_get`), for v18g~~ (closed: holiday F-8 made
`journal.code_of_element` and `data.cups.cached_get` public; F-28 made
`artifacts.history_stamp` and `config.source_of` public).
Spec `2026-09-12-v18d-layering-design.md`.

### v18c — measurement that has never run (done, merged `dfb0984` 2026-09-12)
The calibration report had said "no graded gameweeks" since 2026-09-01
because `gaffer evaluate` hard-coded last season; its default is `None`
now and the report grades **GW2 (n=618) and GW3 (n=652)** on this machine.
`backtest` and `evaluate --decompose` default to `train_seasons[-1]`, a
finished season that survives rollover. `reports/health.json`'s two
structural nulls are filled from the decision ledger's `model_points` and
`my_points` (63 / 70 for GW3). The model's own `e_goals` is banked as
`e_goals_model` beside the blended value, so an evaluation can read the
pre-cap number; the blend is untouched. Each scoring surface says what it
scores — the Journal the model's own XI gross of hits, the Review your
squad with one lane swapped at a time — and GUIDE §3's "70/30" is the
fitted weight. Gate: golden 58 passed, 0 skipped, four expected files
byte-identical, the Inputs re-recorded for the one added column; four
screenshot pairs differing by the sentence alone. Two gate lines were
written wrong and corrected in the spec: the `jq` path, and health's
trigger, which is the advise run rather than `review`. Suite 4458 Python,
988 frontend; pins 51 / 12 / 62. Spec `2026-09-12-v18c-measurement-design.md`.

### v18b — the advice path tells the truth (done, merged `f662d6d` 2026-09-12)
Rulings 2, 3 and 4 of the polish design. The ladder's guard in
`build_advice` caught `Exception` — the exact swallow v17g named as its
lesson — and now catches `GafferError`, `ValueError` and the MILP's
`RuntimeError` for an infeasible rung, so a `TypeError` from a miswired
call propagates instead of being served as a bench swap. The HiGHS → CBC
fallback in `optimize/milp.py` was silent; `_solve` names the solver that
ran, `Plan.solver` carries it, and the solve state's `opt` gains
`solver: "cbc"` only when the fallback fired, so a HiGHS board is
byte-identical. `gather_inputs` and `build_advice` now read `cfg` and never
the cached view: `served.price_falls`, `price_timing.owned_price_falls`
(the switch joined its cache key), `apply_availability` (four switches,
one of them — `current_season` — undocumented until the sentinel found
it) and `save_availability` are *told*; `predict_components` takes a
keyword-only `cfg` through the `Predictions` protocol; a sealed rail
raises a `BaseException` sentinel on any `config_in_force` call during
either half and was planted-fault tested twice. `build_advice` and
`ladder_payload` take `now`; the ladder joined the golden as a fourth
expected file with `wall_s` stripped. Also: the `NameError` at
`calibrate_noise.py:443` (no test had reached the line), the report's
hit line priced off the served `hit_cost` instead of a literal 4, the
brief's note printed once, `run_advise`'s docstring. Found on the way:
the first sealed rail compared a board the recorded adapter cannot
calibrate (ten points off) and was rebuilt on the recorded Inputs; and
two fake FPL clients had never answered `get_entry` behind a warm cache.
Gate: 58 passed, 0 skipped, three expected files and the Inputs
byte-identical to v18a's recording, the ladder file added; every rail
shown to fire. Suite 4434 Python (4445 with the golden), 986 frontend;
pins 51 / 12 / 62. Spec `2026-09-12-v18b-advice-path-design.md`.

### v18a — the gate, back on (done, merged `20185aa` 2026-09-12)
The first sub-cycle of the v18 polish programme
(`docs/superpowers/plans/2026-09-12-v18-polish-programme.md`; design
`specs/2026-09-12-v18-polish-design.md`). The golden board's five
live-model tests had **skipped since the 2026-09-11 retrain** moved every
`models/*.meta.json`, and the suite read green with the gate off. The board
was re-recorded with `--write` — every expected file byte-identical, the
retrain having rebuilt the same models from the same frame — and the
Inputs with `--inputs`, because `--write`'s second gather ran in the tree
the board had just written into and recorded the board's own advice as
`prior_advice`; the recorder now gathers in a fresh tree, so the two modes
agree. The user's ruling on staleness: **skip, never fail, but loudly** —
one `golden_header_or_skip` in `tests/golden_client.py` replaces the two
copies and a third wording, its sentence names the first differing file and
the `--write` command, a rail asserts it, and the gate command in
`CLAUDE.md` carries `-rs`. `tests/test_pipeline.py` runs alone again (its
`_wire` imported `gaffer.advise` while a `load_training_frame` stub was
live); the golden's `time` hush delegates every name but `sleep`. Three
`CLAUDE.md` sentences agents obey were corrected: `advise` chains the brief
since v17d, the v16 rail holds lines not pins, the layout names the v17
modules. Gate: 56 passed, 0 skipped at the tip (54 on the fixture alone);
the pipeline file alone 15 passed; the rail mutation-tested; with `models/`
absent 48 passed, 8 skipped naming the reason. Suite 4427 Python (4418 +
9 golden), 986 frontend; pins 51 / 12 / 62. Also this day, by the user's
decision: the 26 local and 5 remote fully merged branches deleted.
Spec `2026-09-12-v18a-gate-design.md`.

### v17h — This Week's data fetched once; one job hook (done, merged `339f5d1` 2026-09-09)
Review card #c7, the one the review marked **Speculative** — it asked the
grilling to settle first whether per-card fetching is deliberate, and it is,
in three respects the spec's §0 records and the cycle preserved: failure
isolation (each card its own error slot, the v17e §2.6 lesson), reload after
the card's own job, and lazy mount under Radix. What was *not* deliberate is
the per-card **transport**. So `frontend/src/api/pageData.ts` is a subscribed
cache, not a loader: `usePageData(path | null)` holds one in-flight request
and one body per URL, shared across cards and across hub navigations, with
`invalidate` refetching for whoever is mounted rather than merely forgetting.
The cards keep their own effects and their own errors. This Week's first
render fell from **17 GETs to 14** — the hub had been fetching every player's
EP decomposition to read fifteen, and four `JobButton`s were asking the same
liveness question — and `/api/advice/latest` is now read once across the four
hubs instead of once per navigation. `squadRows`/`squadBreakdown` came out of
the hub as pure functions with a 23-case table; `capText` moved to
`ladderText.ts` and the inverted `onLoaded` → hub state → sibling flow behind
`capLine` is gone. `useJobStream` was absorbed into `useJob({ kind } | { path,
slot })`, which streams or polls on its argument alone, and deleted.

Gated in four pre-registered parts, all passing: the hub's test renders from
**three** mocked endpoints with 42 of 42 cases kept and one assertion
*strengthened*; the fetch count 17 → 14 measured by a rail committed against
`main`'s behaviour first, so the control arm lives in `git show 7ec0e0a`;
`grep -rn useJobStream frontend/src` silent; and twelve screenshot pairs, ten
byte-identical and This Week's two explained and then *proved* by re-shooting
`main` with the league-sim cache warm.

**The cycle's one real bug was one it introduced and caught.** Putting
`/api/jobs/current` through the cache hit the pre-registered 13 and broke the
probe: a 204 arrives as `null`, `null` is a *held* body, so after navigating
away and back the button offered a run the single-flight runner could only
409 — the exact failure its own comment was written to prevent. Liveness is
not page data, and nine `com.gaffer` launchd jobs can start a run this tab
never hears about, so the probe left the cache for a shared in-flight promise
in `useJob.ts` and the gate's number moved to 14 rather than the semantics
bending to it. Two other holes surfaced from review: the spec's write table
put the overrides DELETE in the wrong file, and its whole framing —
`apiPost`/`apiDelete` — missed a second class, **a job on one hub that
rewrites an artifact another hub now holds** (`refresh-data`, `field-scrape`),
which is what `invalidatePrefix` exists for. Spec
`2026-09-09-v17h-page-data-design.md` (§7 has the gate numbers), plan
`2026-09-09-v17h-page-data.md`, fourteen branch commits, every task an Opus
implementer with an Opus spec-and-code review between. Pins: routes 51, job
kinds 12, `Config` 62 — none moved, no schema change, no server change.
Python 4425 unchanged; frontend 926 → **986**. Left open: ~~`WhyPanel`'s
guard~~ (closed: kept and pinned by a test, holiday F-98), and the
source-scan half of the invalidation rail cannot see a call on the wrong
branch (stated in its own docstring, which is why the guarded case
has two behavioural tests).

### v17g — `build_advice` as a pure module (done, merged `0efa90b` 2026-09-09)
Review card #c3. `run_advise` splits into `gather_inputs(cfg, client, *,
predictions)` — 269 lines that touch the network, the models and the disk
— and `build_advice(inputs, cfg, *, solver)` — 492 lines that touch
nothing but their argument — with a 31-line `run_advise` left as the
caller. The seam is the new `src/gaffer/inputs.py`: a frozen `Inputs` of
24 fields (a rail asserts the build reads every one), a frozen `Outputs`
of advice, solve state and ladder, two `runtime_checkable` protocols, and
`save_inputs`/`load_inputs` over a directory of parquet plus one
`scalars.json`. Each protocol got both its adapters, because one is a
hypothetical seam and two make it real: `Predictions` is `LiveModels` over
the six heads and `RecordedComponents` over a recorded frame; `Solver` is
`MilpSolver` and the tests' `ScriptedSolver`. Purity forced pure cores
elsewhere — `ladder_payload` in `ladder.py` solves off a state, caps and
a step context it is handed, `trace_context` and `completed` in `served.py`
take the trace they are to charge, and `solve_plan` gained one optional
`price_fall` keyword, the cycle's single `optimize/**` change, ruled by the
user (+11 −2). Gated in four pre-registered parts, all passing on the
first full run: the golden board unmoved and not re-recorded (54 passed, 0
skipped; `git diff` over `expected/` and the header silent); **the same
board rebuilt from recorded `Inputs` with `models/` moved off the machine**
(6 passed), which closes the limit v17c's hand-off note left open;
`inspect.getsource` gone from `tests/test_advise.py` (35 pins → **0**, 53
behavioural tests over two new harnesses — `tests/gather_harness.py`,
which reports the order the calls happened in, and `_predicted()`, which
stubs all six models), with the twenty pins elsewhere redirected through
`tests/advise_source.py` rather than rewritten; and `build_advice` pure
both statically and at run time. The gate earned its keep twice. The static
rail found `save_components` called in *both* halves, banking the
components frame twice a run — invisible to the board, which compares the
advice and the state and not that parquet. And the run-time seal, rewritten
mid-cycle and then **mutation-tested**, was shown load-bearing in both
halves: sealing only `builtins.open` lets a planted read through, because
`pathlib.Path.read_text()` resolves `io.open` and that is the idiom every
loader in `artifacts.py` uses, and an `AssertionError` sentinel is
swallowed by the probe's own `except Exception`, so the sentinel is a
`BaseException`. What the spec did not know when the user approved it:
**seven** file reads on the supposedly pure path — the ladder's components
parquet and prior advice, `hit_bar` and the ladder seed, `build_pool`'s
`top_n`, the price-timing switch and the banked price log (twice), the
ticker's difficulty, and the three chip pricers, which solve through
`opt_kw` and so escaped the ruling — every one closed by passing a value
the build already holds, and `Config` gained no field for any of them. The
count of source pins outside `test_advise.py` was itself wrong twice before
it was right (eighteen by grep, nineteen by AST, twenty by running the
suite): the cycle's own argument read backwards. Spec
`2026-09-09-v17g-build-advice-design.md` (§9), plan
`2026-09-09-v17g-build-advice.md`, 25 branch commits. Pins: routes 51, job
kinds 12, `Config` fields 62, all unmoved. Python 4369 → **4386**,
frontend 926 unchanged — no pixel, no route, no schema, so no screenshots.
Fixture 2,308 KB against a 5,120 KB budget.

### v17f — the served plan, owned once (done, merged `0e5d838` 2026-09-08)
Review card #c1. One frozen pydantic value, `ServedPlan` in the new
`src/gaffer/served.py`, answers "what does the user see for GW N": the
moves with their prices, the weeks with their hit charge, chip, running
bank and trace, the restraint walk, the objective's own week and the
alternatives. Its field names are the advice JSON's own keys, so
`model_dump(exclude_unset=True)` is the write and
`model_validate(payload)` is the read. `serve_rung` returns it;
`advise` decorates and completes it off the solve state it just saved,
so the trace and the price-timing charge are what the solve saw rather
than what tonight's log says; `artifacts.served_plan(gw)` reads it back
and fills prices, banks and the trace for a file written before this
cycle through the same functions. `web/routers/plan.py` fell from 499
lines to a shape adapter with no arithmetic in it — the three coercers,
the second pricing pass, the bank recurrence, the trace call and the
`TRACE` flag are gone — and `meta.py` and `tracking.py` no longer know
the filename, which is now spelled only in `artifacts.py`. Gated on the
golden board (every pre-existing value equal after the new keys are
stripped, then re-recorded), on `GET /api/plan/4` recorded over the
board on `main`'s code and byte-identical after, on the v16 source-order
pins becoming a round-trip test, and on that grep; passed on the second
strip check, which found and kept a decoration the old code carried by
aliasing. Spec `2026-09-08-v17f-served-plan-design.md`, plan
`2026-09-08-v17f-served-plan.md`. Pins: routes 51, job kinds 12,
`Config` fields 62, all unmoved. Python 4360 → **4369**, frontend
925 → **926**.

### v17e — the config in force, one interface (done, merged `0f1a934` 2026-09-08)
Review card #c5. `src/gaffer/config.py` is the only module that opens
`config.toml` or `config.local.toml`, pinned by an AST rail. One read for
everything that is not a person at a terminal, `config_in_force()`
(cached, never raising; `serving_config` deleted, not aliased), one
clearing, `invalidate()` (the view and the price-fall table; the settings
save and the health poll call it), and `load_config(path)` kept as the
loud parser. The four private readers are fields: `price_timing`,
`xg_per_shot`, `news_lineup_providers` (loader-cleaned) and
`Config.solver_top_n()` over `top_n` (`DEFAULT_TOP_N` moved into
`config`). Bounds and the refusal sentence are stated once (`BOUNDS`,
`out_of_range`; the loader and the settings router both use it);
`SettingKey.lo/hi` read `BOUNDS`, and `SettingKey.options` + `label_for`
give the three ladder rows their offered values, served as
`SettingRow.options` with the saved value inserted. The settings router
reads and writes the overlay through `config.read_overlay` /
`write_overlay` / `overlay_and_base` / `value_source` (one parse of each
file per GET). The ladder card renders its selects from the settings rows
it already posts to; `NO_CAP`, `HIT_BARS`, `withCurrent` and the `?? 0.6`
default are gone, and a settings failure has its own callout. Gate (spec
§1): golden board 44/44 unmoved, the rail 31/31, both card greps empty,
screenshots `this-week-lower` + `settings` approved — passed first full
run. Rulings: the v10, v12 W2 and v12 W5 "not a field" rails read the
fields; `tests/conftest.py` clears the view around every test and
offers `patch_view`. Spec `2026-09-08-v17e-config-in-force-design.md`,
plan `2026-09-08-v17e-config-in-force.md`. Pins: routes 51, job kinds
12, `Config` **62**; Python 4329 → **4360**, frontend 923 → **925**. Left
open: the card's settings fetch is one more This Week request until
v17h; one order-dependent flake seen once in
`test_v10_lineup_providers.py` and not reproduced.

### v17d — one weekly pipeline module (done, merged `c6b049f` 2026-09-08)
Review card #c4. `src/gaffer/pipeline.py` holds the weekly run once:
`weekly_run(cfg, *, client=None, train=True, log=print) -> RunResult`
(train → advise → render → brief; `RunResult.record()` is the job
runner's dict, byte for byte). `web/job_kinds.py` defines
`run_train_and_advise` over it and no longer imports the advice router;
`routers/advice.py` keeps request handling only; `cli.py::advise` calls
`weekly_run(cfg, train=False)` and echoes the brief's note, so the
Thursday plist — unchanged — yields a brief and GUIDE §12.4's note is
closed. The brief takes the config in force (`run_brief(gw, cfg=cfg)`).
`tests/golden_client.py` gained `golden_cwd(root, client)`; `tests/test_pipeline.py`
holds the unit tests, the router-import and plist rails, and the parity
gate. Gate (spec §1, four items): golden board unmoved, parity across the
CLI and the job kind on the recorded board with `news_llm_command` stubbed
to `python3 -c "print('…')"` (both advice files equal the expected, both
briefs pass their check), the two greps empty, the plist byte-identical to
`main` — passed first run, 44 tests in 475 s. Protected-file rulings: the
CLI rails (v4c ×3, v13, v16, `test_cli.py`) stub `run_brief`; two job-kind
rails import from `job_kinds`; v7c's train stub carries a length. Incident:
the plan's Task 2 red step ran the real trainer and rewrote `models/`
(no backup existed); the golden was re-recorded with `--write` on a
worktree of `main` at `0cff561`, levers identical, numbers moved with the
models (spec §10). Spec `2026-09-07-v17d-pipeline-design.md`, plan
`2026-09-07-v17d-pipeline.md`. Pins unchanged (routes 51, job kinds 12,
`Config` 59); Python 4317 → **4329**, frontend 923 unchanged. Left open:
the brief's failure note can print twice in `logs/advise.log` (as
`gaffer brief` already does); `advise.py`'s docstring still says "the
whole weekly pipeline"; ~~`models/` has no backup until `com.gaffer.backup`
is installed~~ (closed: the install box records `backup` loaded on
2026-09-14, holiday F-101).

### v17c — the golden board harness (done, merged `ee02520` 2026-09-08)
The gate for v17d–v17g: `tests/test_golden_board.py` runs `run_advise` over
recorded FPL responses in a frozen working directory and compares the
advice JSON and the solve state byte for byte with committed expected
files. `tests/golden_client.py` holds the whole harness: `RecordedClient`,
the second adapter behind `run_advise(cfg, client)` (one `_get` override
over a gzip bundle; never a socket, never a `data/raw` dump), the
`RecordingClient` that made it, `golden_config()` as literals and its TOML
writer (round-tripped through `load_config`; no `[odds]` table;
`[optimizer] price_timing` written explicitly because it is a module-level
reader outside `Config`), the scratch tree (`models/` and `data/history/`
symlinked and SHA-256-pinned, Core Insights frozen into the fixture,
`config.toml` written so `serving_config()`'s hidden reads see the golden's
values), `strip_volatile`, the lever counts, and `python -m
tests.golden_client --record | --write`. Recorded GW4 on 2026-09-08 at the
starting knobs (`max_hits 2`, no transfer cap, `hit_bar 0.60`, horizon 6):
759 responses in a 543 KB bundle, fixture 960 KB; the board carries two
restraint steps taken and one refused (53%), an objective at 2 hits served
at 1, twelve chip rows, a live league tilt, a bench of four with a vice and
a six-week plan. Gate (spec §1, five items, pre-registered): passed on the
first full run — twice green at 62 s and 61 s, every lever floor met, the
skip rule tested both ways, size under budget, security greps empty. A
retrain or re-ingest skips the module with the file named; `--write`
re-records the expected files over the same bundle. Reviews found four
things worth recording: `gzip.open` takes no `mtime`; `price_timing` was
invisible to the round trip; nothing on the advise path writes under
`data/history/` or `models/` (a third golden test now re-hashes after every
run); the recorder keeps `refresh_live`'s politeness sleep and only the
replay silences it. Spec
`docs/superpowers/specs/2026-09-07-v17c-golden-board-design.md` (§10), plan
`2026-09-07-v17c-golden-board.md`, fifteen branch commits, no change under
`src/`. Pins unchanged (routes 51, job kinds 12, `Config` 59); Python 4288
→ **4317** (the golden file adds about a minute to the default suite;
`-m "not golden"` deselects it), frontend 923 unchanged. Left open: the
golden runs only on the machine that holds the models it was recorded
under, until v17g records at the `Inputs` level — **closed by v17g**,
whose part-2 gate rebuilt the board with `models/` moved off the machine.

### v17b — restraint narrated once, on the server (done, merged `b1b3b7e` 2026-09-08)
`src/gaffer/ladder.py` is the one author of the ladder's prose: every rung
carries `label` (`bank`, `free transfers only`, `1 hit`, `no cap`), every
step `line` (`bank → free transfers only: taken, 75% — …`), the served
`restraint` block `label`, `hit_cost` and `line` (the v16 CLI sentence,
`restraint: free transfers only; the step to 1 hit was refused, 45% — …`)
and the `objective` block `line`. `serve_rung` takes `hit_cost`; `advise.py`
passes `cfg.hit_cost`. `load_ladder` and `ladder.narrated(advice)` backfill a
v16 file. The CLI, the brief's facts (steps as `{line, taken}`, prompt v3),
MovesCard and LadderCard render the strings; `rung_label`, `restraint_line`,
`objective_line` are private, both TS `rungLabel`s, `restraintText`,
`stepText` and the `hits * 4` literal are gone; hits are priced off the
served cost with `Config.hit_cost` as the fallback. Spec
`docs/superpowers/specs/2026-09-07-v17b-restraint-prose-design.md` (§10 has
the gate numbers and the paired-run ruling), plan
`2026-09-07-v17b-restraint-prose.md`, twelve branch commits; the Opus
implementer was rate-limited after two helpers, so the orchestrator finished
the server tasks and Sonnet took the frontend and the rail, each under
review. Gate (surface + artifact, pre-registered, passed): `gaffer advise
--fast` on `main` and on the branch back to back differ only in the
run-to-run noise a same-code pair also shows (one EP 0.01 from the live
lineup feed) with every served decision identical and the new keys exactly
the five on the advice and two on the ladder; the rail
`tests/test_v17b_prose.py` + `restraint-prose.test.tsx` holds for every rung
key; both frontend greps empty; four screenshots approved. Review fix:
`ladder.narrated`, so a brief over a v16 advice on disk keeps its step lines.
Pins unchanged (routes 51, job kinds 12, `Config` 59); Python 4271 →
**4288**, frontend 910 → **923**. Left as is: the 178 KB rail fixture; the
HTML report template's own `hits * 4`.

### v17a — the wire types, one command (done, merged `400c2f5` 2026-09-07)
`npm run types` (from `frontend/`) writes `schemas.json` and
`types.generated.ts` from one module, `frontend/scripts/gen_types.ts`, which
owns the `json-schema-to-typescript` `OPTIONS`, spawns the Python half
`scripts/gen_types.py` (now with `--check`), and compiles; `npm run types --
--check` writes nothing and exits 1 naming every file that drifted. Node
runs the `.ts` natively (type stripping, unflagged since 22.18; 26.3 here).
The vitest drift test imports the driver's `render`, so `OPTIONS` has one
definition; CLAUDE.md's twelve-line node one-liner is one command. Spec
`docs/superpowers/specs/2026-09-07-v17a-types-design.md` (§10 has the gate
numbers), plan `2026-09-07-v17a-types.md`, ten branch commits, Opus
implementers under Fable spec and code review. Gate (surface, pre-registered,
passed first run): a hand-edited `types.generated.ts` and a hand-edited
`schemas.json` each made the check exit 1 naming that file and the writer
cleared each with an empty diff; one `bannerComment` in the tree; zero
`input-type=module` in CLAUDE.md. Review findings fixed on the branch: the
entry-point guard failed open under a symlinked checkout (`resolve` vs Node's
realpathed main module; now `existsSync` + `realpathSync`); the banner had
dropped the model edit from "commit all three". Pins unchanged (routes 51,
job kinds 12, `Config` 59); Python 4267 → **4271**, frontend 910. Out of
scope and still so: the eleven hand narrowings in `types.ts`, each with a
reason in `NARROWING_REASON`. Programme tracker:
`docs/superpowers/plans/2026-09-07-v17-tracker.md`.

### v16 — restraint and the brief (done, merged `9f5be20` 2026-09-07)
The ladder decides how many changes the advice commits to; the user records
why they deviated; a grounded brief replaces the template digest. Spec
`d69579c` (`specs/2026-09-06-gaffer-v16-restraint-brief-design.md`), plan
`80ea715` (13 tasks, 13 rulings), branch `v16-restraint` off `main` at
`80ea715`, Opus implementers under Fable's review, `advise.py` diff shown to
the user before its commit.
- [x] `Config.hit_bar` (0.60, bounded 0.5–0.95) and a Settings row.
- [x] `ladder.walk` / `explain_step` / `serve_rung` inside `build_ladder`;
  `LadderPayload.bar/chosen/steps/served_note`; `recommended` by moves,
  recomputed at GET time (R4).
- [x] `advise.py`: state saved, ladder built, then the served plan from
  `serve_rung`; `Advice.objective/restraint`; CLI restraint + objective
  lines; the rung's own captain unless a note explains the sweep's.
- [x] `PlanTimeline.objective` traced beside the served plan; the board's
  "The objective wanted" block on Plan A.
- [x] `decisions.py` + `GET/POST /api/decisions/{gw}` (R11 states), the
  Review join and by-reason table, the This Week panel.
- [x] `brief.py` + `GET/POST /api/brief` as an anonymous job (R1: no
  thirteenth kind), chained after the web advise job, `gaffer brief` (R9),
  the Friday headline; prompt version 2 after R2.
- [x] `scripts/v7b_replay.py --arm restraint` (R10); R1: mean 1835 vs raw 1844 inside a 48-point spread, hits 5 vs 15.
- [x] Pins: routes 49 → 51, `Config` 58 → 59, job kinds 12; Python 4170 →
  4266, frontend 893 → 910.
- Deferred: the in-app chat (Candidates 10); a rule that the walk never
  steps above the objective's own hits (GUIDE §12.4); more reason codes.

Plan `2026-09-06-gaffer-v16-restraint-brief.md`.

### v15 — leagues (done, merged `5bf0ed8` 2026-09-06)
Every private league in the hub, one focus league drives the solver, a manual
stance at full tilt. Brainstormed with the visual companion on 2026-09-06
(layout B: an overview tab, then drill in), spec `c90d8dc`
(`specs/2026-09-06-gaffer-v15-leagues-design.md`), plan `0fb7531`, branch
`v15-leagues` off `main` at `0fb7531`, 15 commits, Opus implementers under
Fable's review.
- [x] `league_mode.apply_stance` + `Strategy.source`; one added call in
  `advise.py` (shown to the user first).
- [x] `Config.stance`; `[league] focus` in the overlay resolved into
  `Config.league_id` by the loader — no reader of `league_id` changed.
- [x] Settings rows "Focus league" (a reader named `focus`, plan R7, so the
  v12 W5 pin that the whitelist never names `league_id` holds) and "Stance"
  (new `choice` kind, rendered as a Segmented in Model → Settings).
- [x] `GET /api/league/leagues`: private rows with rank/move/gap/would from
  the entry payload plus one standings page each, public rows as a rank
  line, cached 5 min per entry; the focus, the stance and the focus tilt come
  from config on every request.
- [x] `league_id` on race / rivals / rival / sim / what-if; a non-focus
  league computes its own display Strategy from the histories the race
  already fetched (R4) and never tilts; the focus race applies the manual
  stance at once (R2); standings page to the user's row, capped at 4 pages
  (R1); the sim cache keyed by league.
- [x] League hub: Leagues tab first, `?league=` drives the other three, focus
  and stance written through `/api/settings` with a toast on refusal, the
  league name in the header with a back link, the "plan is set by" note;
  This Week's tile names the focus league and flags a manual stance.
- [x] Pins: routes 48 → 49, `Config` 57 → 58, job kinds 12; Python 4110 →
  4170, frontend 866 → 893.
- Deferred: blended stance (Candidates 9); per-league stance overrides;
  head-to-head leagues; a CLI overview command.

Plan `2026-09-06-gaffer-v15-leagues.md`.

### v1 — core advisor (done)
- [x] LightGBM component models (minutes p_play/p60, goals, assists, CS via team model, saves, bonus)
- [x] Multi-period MILP squad/transfer/chip optimizer, 3-GW receding horizon
- [x] CLI (`gaffer advise`, `gaffer backtest`)

Spec `2026-08-23-fpl-ml-advisor-design.md`, plan `2026-08-23-fpl-ml-advisor.md`.

### v2 — calibration, odds, league (done)
- [x] Probability calibration layer
- [x] Bookmaker odds blend for CS (fixed 0.7 prediction-time blend)
- [x] League mode: rival tracking + rank-aware EP tilt
- [x] Penalty-save EP; scoring-table bonus multiplier
- [x] `gaffer live` in-gameweek tracker

Spec `2026-08-24-gaffer-v2-design.md`, plan `2026-08-24-gaffer-v2.md`.

### v3 / v3.1 — web UI + fixes (done)
- [x] Local FastAPI + React web UI (advise, squad, league, live pages)
- [x] Fix cycle (GW19/20 chip horizon, differential tagging, etc.)

Spec `2026-08-24-gaffer-v3-ui-design.md`, plan `2026-08-24-gaffer-v3-ui.md`.

### v4a — measure (done, merged `b36a430` 2026-08-25)
Spec: `specs/2026-08-25-gaffer-v4a-measure-design.md` · Plan: `plans/2026-08-25-gaffer-v4a-measure.md`
- [x] BPS restatement for 2026/27 rules (CBI per-3, tackled −1 removed) with fixture-join bonus re-derivation
- [x] Evaluation harness: stratified metrics (zeros/blanks/tickers/haulers), log loss, reliability bins
- [x] OpenFPL/FPLReview benchmark mode (walk-forward 2024-25)
- [x] Oracle (perfect-foresight) replay + h1/h3 decomposition
- [x] `gaffer evaluate` CLI + `/api/quality` + Model Quality UI page
- Key results: haulers RMSE 5.245 vs OpenFPL 5.142 (~2% gap, half the training data);
  zeros 1.074 vs 0.818 (team-news gap); CS head badly calibrated (LL 0.619);
  h3 beats h1 by 2.79 pts/GW; planning ceiling ≈175 pts/season; forecast gap dominates.

### v4b — model (done, merged `5c97fb1` 2026-08-25)
Spec: `specs/2026-08-25-gaffer-v4b-model-design.md` (§13 = full outcome) · Plan: `plans/2026-08-25-gaffer-v4b-model.md`
- [x] Understat ingestion (site moved to JSON endpoints mid-cycle — client rewritten; 44,797 player-match rows, 92.9% id-mapped, 20/20 clubs every season)
- [x] Dixon-Coles team head (G1: CS log loss 0.6076 → 0.5474 controlled, honest reliability bins; ξ=0.0065)
- [x] Shin devigging + football-data closing odds (1,520/1,520 fixtures matched)
- [x] Fitted odds blend: w=0.80 via 1-SE rule (raw argmin 1.0 won on noise vs a sharper odds source than serve time)
- [x] xG/team/shrunken features (G2: benchmark haulers 5.245 → 5.184, within 0.8% of OpenFPL; k=20)
- [x] AGS odds layer (G3 no-key half proven byte-identical; live spot-check pending the odds API key)
- [x] Final adversarial review: 4 blockers found + fixed + re-verified (MERGE verdict); deferred nits recorded in spec §13
- Suite: 711 Python + 58 frontend, tsc clean

### v4c — decide (done, merged `2e6c454` 2026-08-26)
Spec: `specs/2026-08-25-gaffer-v4c-decide-design.md` (§12 = full outcome) · Plan: `plans/2026-08-25-gaffer-v4c-decide.md`
- [x] Scenario re-solving: N=40 noised solves → move-frequency gating (D1: 1818 vs 1743 raw, fewer transfers/hits) + CLI/UI "% of sims"
- [x] FT/hit shadow price λ(k,t) DP (multi-spend recursion; plan's sketch was degenerate) — D2 pass: 1814 vs 1810, hits 16 vs 18
- [x] Chip optimal-stopping thresholds θ_t — D3 pass, the cycle's big win: +73 total, chip points 555 vs 432, nothing stranded
- [x] Objective craft: itb 0.08, convex bench curve, ft_use_penalty 0.2 (measured inside D2)
- [x] Replay-calibrated decision_priors.json asset + `gaffer calibrate-decisions`
- [x] DGW/BGW `chip_scenarios.toml` population — hook shipped here, populated in v10b from the *published* fixture list (scheduled doubles at p=1.0); the Crellin-style projections for *unannounced* rearrangements are still not a thing this tool does
- [x] Final adversarial review: 8 blockers fixed (incl. wildcard FT-bank double-charge = the λ×θ anomaly mechanism, confirmed; calibrator decontaminated), re-measured: D2 +43, both-on 1865 (+55) — MERGE
- Suite: 944 Python + 62 frontend; advise wall-clock 62.8 s with the full stack on

### v4d — compete (done, league mode v2)
Spec: `specs/2026-08-26-gaffer-v4d-compete-design.md` (§12 = full outcome) · Plan: `plans/2026-08-26-gaffer-v4d-compete.md`
- [x] z-dial with tanh λ map + z_deadband 0.25 (review amendment), σ from league history with fallback chain [8, 30]
- [x] Observed-squad covering: threat-softmax weights → cover table → anchored tilt_ep v2 (normalized so chase can't discount hit_cost/ft_value/itb)
- [x] EO-aware captaincy with 0.15-xPts override margin; "last armband" notes in CLI/report
- [x] Tier-resolved live EO (300-sample top-10k, honest SE, graceful degradation)
- [x] Gate E1 PASS (adapted to shadow-rival replay — API rollover destroyed 2025-26 rival data): wins 3–3, gap-0 cost 0, −10 deficit converted +7; confounded pre-fix run recorded
- [x] Final adversarial review: FIX-FIRST, 4 blockers + 4 important fixed (whatif percent/fraction mismatch the sharpest), re-verified
- Suite: 1034 Python + 64 frontend, tsc clean

### v5 — news (done, minutes/news ingestion)
Spec: `specs/2026-08-26-gaffer-v5-news-design.md` (§12 = full outcome) · Plan: `plans/2026-08-26-gaffer-v5-news.md`
- [x] `data/news/` package: premierinjuries (label-driven parse of the real table, 77/83 matched, 61 dated returns live) + FFS lineups (degrading — real page shape pending) + precedence normalizer with percent statuses
- [x] Availability v2: per-injury-type horizon decay with return-gw zero-floor (curves DORMANT — Transfermarkt club-history page doesn't exist; flat 0.7 is the shipped, tested fallback)
- [x] ThreeModeModel {DNP, sub, start} replaces the heads (ablation: neutral-to-positive, ships); congestion + shrunken-mode features BUILT but withdrawn from the model per gate N1
- [x] Gate N1 FAIL on its ≥0.05 target, fully attributed by 3-arm ablation (features regress zeros — one-season cup coverage = season indicator; model swap wins); shipped config zeros 1.069 vs 1.073 baseline, nothing worse
- [x] Gate N2 instrumented + live smoke: 612 shadow rows, 23 players moved by news (unflagged players zeroed a day ahead of the flag); verdict accrues via `gaffer evaluate --news-shadow`
- [x] Final adversarial review: 2 blockers + 7 importants fixed; re-verify caught 1 new defect + 1 residual, both fixed
- Suite: 1190 Python + 64 frontend, tsc clean

### v5.1 — news completion (done, merged `388da4a` 2026-08-26)
Spec: `specs/2026-08-26-gaffer-v5.1-news-completion-design.md` (§5 = outcome)
- [x] FFS predicted-lineups parser on the real page (photo-code join, Scout Picks widget guard; 277 hints live)
- [x] Transfermarkt per-player calibration: 3381 spells, 504 players, 16 typed curves committed — typed decay live

### v6 — cockpit (done, pen EP + noise gate + decision-cockpit UI)
Spec: `specs/2026-08-27-gaffer-v6-cockpit-design.md` (§9 = full outcome) · Plan: `plans/2026-08-27-gaffer-v6-cockpit.md`
- [x] Penalty-taker EP: event-based share_hist (172 events, takers ≈0.83), constant 0.13 league rate + drift notice, (1−w) AGS delivery — Gate P1 audit PASS (max +0.61 new taker, incumbents ≈+0.1)
- [x] Calibrated scenario noise: fitted asset (13 cells, σ 1.953, Newton mean-preserving clip) — Gate S1 FAIL (heuristic 1785 vs calibrated 1761, −24 on ±5): residual σ conflates forecast error with irreducible variance; heuristic stays default, opt-in path parked for an estimation-only σ
- [x] Cockpit UI: chip workbench (threshold bars, wildcard diff, What-If re-solve), why-this-plan panel (EP breakdown + pen annotation + run diff), news transparency panel (per-source evidence), N2 scoreboard on Quality
- [x] Adversarial review FIX-FIRST (3 blockers) + re-verify FIX-AGAIN (3) — all fixed, third pass clean via gates
- Suite: 1338 Python + 88 frontend, tsc + build clean

### v7-ui — command centre (done, full UI redesign)
Spec: `specs/2026-08-29-gaffer-v7-ui-design.md` (§12–13 = smoke + outcome) · Plans: `plans/2026-08-29-gaffer-v7-ui.md`, `plans/2026-08-30-gaffer-v7-ui-polish.md`
- [x] Foundation: Tailwind v4 (locked dark design language as tested `@theme` tokens), Radix primitives, Recharts; 13-component kit incl. position-identity `PosBadge`
- [x] Job runner: single-flight streaming `JobRunner` (SSE + ring-buffer replay + heartbeat, thread-routed stdout) running advise/evaluate/refresh-data/news-shadow from the browser; legacy rerun endpoints deleted (single lane)
- [x] Six hubs replace 13 pages: This Week / Planning / Players / League / Live / Model; `frontend/src/pages/` deleted
- [x] New capabilities: 3-GW plan timeline, player compare, Dixon-Coles fixture matrix (winsorised 0–1 scale), decision journal with deadline guard + `late run` badge
- [x] Fully responsive (card-mode tables, bottom tab bar) + `gaffer ui --lan` with QR; cold-clone sweep suite (found + fixed config 500s)
- [x] Adversarial review FIX-FIRST (2 blockers + 11 importants + 9 nits) → re-verify MERGE → 9 residuals closed → editorial polish round from user walkthrough (position colours, 6 legacy components restyled onto the kit, 20-fix sweep)
- Suite: 1464 Python + 245 frontend, tsc + build + `uv lock --locked` clean; backend model code untouched

### v7-model — zeros + honest noise (done, merged `1b93b9d` 2026-08-30; user chose option (b))
Spec: `specs/2026-08-30-gaffer-v7-model-design.md` (§9 = gates + the three-way decision) · Plan: `plans/2026-08-30-gaffer-v7-model.md`
- [x] Zeros diagnostic: the error is regulars-who-sit (news-shaped), not fringe; I2 fringe features proven underivable from stored data
- [x] Gate Z1 FAIL — isotonic DNP recalibration ships OFF (zeros 1.063→1.053, bar was 1.042; strict Pareto improvement, user may flip)
- [x] Gate S2 PASS on the literal rule — estimation σ (K=5 bagged ensemble, global 0.069) replay 1908 vs heuristic 1785; **review's raw control scored 1914: the σ disables gating rather than sharpening it** → three-way decision (heuristic / estimation / no gating) escalated, merge withheld
- [x] Open finding: v4c D1 sign reversal — scenario gating was +75 in v4c, −129 on today's model; unbisected
- [x] N2 first news verdict — **banked 2026-09-02 under v12 W2** (`gaffer evaluate --news-shadow`): GW2, n=620, Brier news 0.1276 vs flags 0.1191, MAE 13.29 vs 13.02, flags ahead on both; one gameweek, so a residual and not a verdict (CONVENTIONS §5)
- Suite on branch: 1523 Python + 251 frontend, tsc clean; serving guards added (non-estimation asset refused when flag True; calibrate-noise refuses unsafe overwrite)

### v7b — measurement cycle (done, merged `8aeb3d6` 2026-08-30)
Spec: `specs/2026-08-30-gaffer-v7b-measurement-design.md` (§5–7 = results, corrections, evidence appendix)
- [x] Q2: D1 sign reversal attributed (single-seed) to the v5 minutes-head swap (+27 legacy vs −61 current, same harness); harness and frame ruled out; the swap itself still justified (+47 ungated)
- [x] Q1: 3-seed error bars — spread 116 swamps every arm gap; the S1/S2 ±120s were draw luck
- [x] Q3: composite-σ floors monotonically worse; no re-noised gate beats raw
- [x] Mechanical verdict: KEEP option (b) — all differences within seed noise; raw anchor 1914 reproduced and logged
- [x] N2 first news verdict — **banked 2026-09-02 under v12 W2**: GW2, n=620, Brier news 0.1276 vs flags 0.1191, MAE 13.29 vs 13.02, flags ahead on both. One gameweek, so a residual and not a verdict (CONVENTIONS §5)
- 12 replay runs + 1 probe; suite 1548; no serving changes

Plan `2026-08-30-gaffer-v7b.md`.

### v7c — foundations (done, 2026-08-30)
Spec: `specs/2026-08-30-gaffer-v7c-foundations-design.md` (§8 = outcome + evidence) · Plan: `plans/2026-08-30-gaffer-v7c-foundations.md`
- [x] F1 daily availability snapshot: `gaffer snapshot` → append-only `data/live/availability_log.parquet` (idempotent per UTC day, atomic rewrite, never raises); web job kind; launchd plist shipped — **run `scripts/install_automation.sh` to activate the 17:00 daily job**
- [x] F2 multi-seed standard: `v7b_replay.py --seed-bases a,b,c` + `MULTISEED_DONE` aggregate; `seed_stats.py` with config-mismatch guard (refused the q2-ctrl mix on first use — its 1786 is a chips-off control, not the S2 heur 1785); `CONVENTIONS.md` (8 rules) linked above
- [x] F3 pen-term tracker: `gaffer track-pens` → `reports/pen_tracker.json`; GW1: 2 pens, both by predicted first-choice takers (hit 1.00), 0.100/team-game vs served 0.13, instrument xg_gap (covered_rows 256)
- [x] Review: 1 blocker (confounded seed-spread evidence) + 4 importants (team_games retro-stamp bias, per-week Understat coverage, atomic log rewrite, gated-arm loop tests) — all fixed; residuals in spec §8
- Suite: 1619 Python + 251 frontend; protected files zero diffs; no frontend change

### v7d — cockpit polish (done, 2026-08-30)
Spec: `specs/2026-08-30-gaffer-v7d-cockpit-polish-design.md` (§9 = outcome + evidence) · Plan: `plans/2026-08-30-gaffer-v7d-cockpit-polish.md`
- [x] Fast advise: `gaffer advise --fast` + `advise-fast` job kind + This Week button — 78s vs ~6 min swept (rides the pinned `scenarios_n=0` rail; v7b proved the gate is a no-op under option (b))
- [x] Pen tracker card in Model hub (`GET /api/pens`, `track-pens` job kind + button); snapshot button; player names are the explain control in Compare + the explorer (`Card` heading slot)
- [x] Light theme: three-state toggle (system/dark/light), `[data-theme]` token overrides, boot script, WCAG-checked palette; review blocker = Tailwind v4 bakes opacity-modifier utilities to dark hex in the compiled CSS → soft tokens + a mutation-tested built-CSS guard (and: Tailwind's scanner reads comments — naming a class in prose regenerates it)
- [x] Z1 flip shipped separately (`826ff6b`): `DNP_CALIBRATION_DEFAULT = True` by user decision — takes effect at the next `gaffer train`
- Suite: 1636 Python + 302 frontend (+1 skip), tsc clean; protected files zero diffs

### v8 queue (approved 2026-08-30, all seven cycles green-lit)
Proposal: `specs/2026-08-30-gaffer-v8-research-proposal.md`. Order fixed by dependency + data accrual;
user decisions recorded: LLM presser classifier runs via headless `claude -p` (user's Claude
subscription — no API key/spend, pluggable + degradable); v8f alerts approved; v8c top-10k
entry-API scrape approved.
- [x] v8a minutes intelligence — done 2026-08-31, spec §9 = outcome. G1 withdrew ALL six feature arms (zeros regressed on every one — the gap is news-shaped/serve-time, not historical-features); shipped instead: notable-absence damp (≥11 resolved starters, unflagged players only), `claude -p` presser classifier (no-tools pinned, chunked, shadow-first, serving OFF), P(start) eval metrics, manager-tenure asset (89 spells). Review blocker: mixed-dtype sort made serve-time priors one match stale + G5 taught that replay baselines must be re-banked after serving-default flips (banked 1876 was pre-Z1; branch ≡ main at 1844).
- [x] v8c field intelligence — done 2026-08-31, spec §8 = outcome. Field scrape live (300 top-10k squads banked GW2, weekend launchd job), correlated mini-league MC (shared weekly factor, measured corr 0.590/0.675; P(win) 36% ± 1.7, exp finish 5.6/50), what-if router, sword/shield EO. G2 caught 4 live-data defects + review caught 3 probability-layer blockers (BB snapshots, estimation-σ misuse, independence overclaim).
- [x] v8b decision loop — done 2026-08-31, spec §7 = outcome. Four graded lanes (transfers/captaincy/bench/chip) vs deadline-guarded advice, in pts + Δwin% (paired-seed league sim); reconciliation gate EXACT on GW1 real data; decision ledger + hindsight XI + season summary; Review tab (5th Model tab), 9th job kind, Tuesday launchd. Review blocker: pricing rebuilt a different counterfactual than grading — lanes now built once and priced identically. First fully-graded row lands when GW2 data_checked flips — eyeball it.
- [x] v8d live matchday — done 2026-08-31, spec §4 = outcome. Auto-sub projection (formation-legal walk, vice inheritance, blank/DGW-aware), live EP race chart w/ pinned rival + pre-GW reference, league safety strip, autosub-aware projected column. (Live bonus already existed since v6.) G1 live arithmetic exact; review: blank-GW + DGW-EP biases fixed, brute-force autosub equivalence 0 divergences.
- [x] v8e solver trust — done 2026-08-31, spec §4 = outcome. Editable availability pins (authoritative last pass, DGW-whole-first-GW, model reading banked), 20-solve sensitivity sweep (signed margin, seed-independent of the advice draws; first live result: modal plan 5/20 — coin-flip board), drafts CRUD+compare (min-horizon scoring), chip sanity rails. Review: both blockers were wrong sentences to the manager (backwards negative margin; FH draft mis-scoring); chip-frequency claim dropped as structurally impossible rather than faked.
- [x] v8g honest uncertainty — done 2026-08-31, spec §4 = outcome. Calibration cards (reliability curves incl. P(start), ledger-sourced scatter, biggest misses), outcome-variance EP bands + haul/blank chips (review caught the estimation-σ trap AGAIN — dead 0% chips/blank-100% certainty; now quadrature with OUTCOME_VAR_PER_EP, one uncertainty answer across tabs), counts-not-percentages confidence, compare radar. The cycle named for honesty needed its review most.
- [x] v8f daily companion — done 2026-08-31, spec §4 = outcome. Price log banked daily (626 rows, idempotent per UTC day), starred watchlist cloning the pin pattern, Friday briefing + Tuesday debrief as pure-reader artifacts with an osascript notification (both built on real GW1 data), real EP movers in the retrain diff (absent on the first run, 5 named on the second). Review FIX-FIRST with no blockers; the sharpest of the four was a NaT deadline parsed under a guard and then multiplied outside it. The queue closes — user must re-run `scripts/install_automation.sh` for the four new plists.

Specs and plans: v8a's spec
`2026-08-30-gaffer-v8a-minutes-intelligence-design.md`, plan
`2026-08-30-gaffer-v8a-minutes-intelligence.md`; v8b's spec
`2026-08-31-gaffer-v8b-decision-loop-design.md`, plan
`2026-08-31-gaffer-v8b-decision-loop.md`; v8c's spec
`2026-08-31-gaffer-v8c-field-intelligence-design.md`, plan
`2026-08-31-gaffer-v8c-field-intelligence.md`; v8d's spec
`2026-08-31-gaffer-v8d-live-matchday-design.md`, plan
`2026-08-31-gaffer-v8d-live-matchday.md`; v8e's spec
`2026-08-31-gaffer-v8e-solver-trust-design.md`, plan
`2026-08-31-gaffer-v8e-solver-trust.md`; v8f's spec
`2026-08-31-gaffer-v8f-daily-companion-design.md`, plan
`2026-08-31-gaffer-v8f-daily-companion.md`; v8g's spec
`2026-08-31-gaffer-v8g-honest-uncertainty-design.md`, plan
`2026-08-31-gaffer-v8g-honest-uncertainty.md`.

### v9a — pitch view (done, merged `02cf26e` 2026-08-31)
Spec: `specs/2026-08-31-gaffer-v9a-pitch-view-design.md` (§4 outcome) · Plan: `plans/2026-08-31-gaffer-v9a-pitch-view.md`
- [x] FPL-style pitch as the This Week default: formation rows + bench strip, C/V armbands, shirt kits, difficulty-tinted next-fixture chips (odds-implied ticker), Table one toggle away
- [x] Asset cache `/api/assets/{shirt,photo}/{code}`: bootstrap allowlist, bundled SVG fallbacks, magic-byte poisoning guard, nosniff, no redirects, 2MB cap; photos banked for v9b
- [x] Serve-time identity in unprotected `web/identity.py` — banked advice artifacts byte-untouched (railed); every existing advice file gains the fields without a re-solve
- [x] Review FIX-FIRST → fixed: null-team plain-shirt fallback (was a blank gap), HTML-200 cache-poisoning guard; deferred: identity memoisation, weeks=2 tint window (recorded)
- Suite: 2746 Python + 498 frontend; protected diffs zero

### v9b — UI polish (done, merged `b8a289e` 2026-08-31)
Spec: `specs/2026-08-31-gaffer-v9b-ui-polish-design.md` · Plan: `plans/2026-08-31-gaffer-v9b-ui-polish.md`
- [x] Identity chips (PlayerCard horizontal variant) on Live, rival squads, review misses; portrait in ExplainModal from the v9a photo cache; review lanes stay text (codes discarded server-side — pinned so nobody fabricates the link)
- [x] kit/Skeleton + kit/Toast (aria-live outlet; star failure-only, pin/override/draft both halves); skeletons on all four job panels via JobButton.onRunning
- [x] Timeline difficulty chips (client-side join, absent-not-wrong on every missing link); empty-state audit; 390px pass — zero bare tables tree-wide (railed)
- [x] Review FIX-FIRST → fixed: per-code star revert (whole-array snapshot wiped concurrent stars), toast timer/id hygiene (recycled ids dismissed later toasts), the thirteen unwrapped tables
- Suite: 2746 Python (zero .py in diff, railed) + 553 frontend; chart-token + light-theme audit closed as already-clean (recorded, not padded)

### v9c — model debt (done, merged `41980e4` 2026-09-01)
Spec: `specs/2026-08-31-gaffer-v9c-model-debt-design.md` (§4 = arm numbers, club-leak measurement, replay verdict) · Plan: `plans/2026-08-31-gaffer-v9c-model-debt.md`
- [x] Red cards priced for the first time: `rc` in ROLL_STATS + shrunk rate (`SHRINK_K_CARD=20`) — arm run three times (two invalid runs recorded, not overwritten; the disconnected-lever lesson) → ship at −0.001/+0.001/0.000 vs 0.005
- [x] `team_code` retro-stamp leak closed for three consumers via as-of `club_code` (fixture join, 100% match rate, 0.94% of rows diverged — Ward-Prowse demo); understat own-side + congestion deliberately unswitched → **v9d residual**
- [x] `p_attacking_haul` split from the band's `p_haul` at the serving boundary (third decoration); labels railed
- [x] Job timeout/cancel via SIX orchestrator-authorized protected edits (jobs.py + routers/jobs.py + advise.py atomic write + B1 stdout guard) — live-verified: mid-run cancel 200, lane freed, replacement's log intact
- [x] Replay gate PASSES: branch 1857.3 (spread 25) vs re-run main 1874.3 (spread 107), paired deltas +27/−86/+8 — within seed noise
- Residuals: v9d two unswitched club consumers; SSE worker-pinning; cancel message reuses timeout wording; job-timeout name covers all 12 kinds
- Suite: 2825 Python + 554 frontend; the v9 queue closes

### v9d — debt close + calibration monitoring (done, merged `728236d` 2026-09-01)
Spec: `specs/2026-09-01-gaffer-v9d-design.md` (§5 = G1/G2 numbers) · Plan: `plans/2026-09-01-gaffer-v9d.md`
- [x] Club leak fully closed: Understat own-side + congestion cup lookup on `as_of_club` — G1: 0.92% rows changed with match rate **up** 98.79%→99.28%, congestion 0.10%; G2 replay identical arms, explained (no head claims the switched columns — hygiene ahead of any future claim)
- [x] Calibration monitoring: `gaffer evaluate --calibration` → per-GW + cumulative Brier/reliability for p_play/p60/p_cs/p_haul at fixture grain, as-of guarded by *first* kickoff; `GET /api/model/calibration` + Model-hub card; p_cs cumulative-only (20 clubs < 30 floor)
- [x] Per-kind abandon timeouts (fast kinds 120s) + a cancel that says "cancelled" — two authorized `web/jobs.py` line-groups; single-process contract documented + railed
- [x] Identity memo (mtime-keyed, locked, bounded) — four parquet loads/request → cached
- [x] Review FIX-FIRST (3 blockers: arbitrary-player clean sheets, DGW fan-out, permissive as-of) → re-verify caught 2 more (racy eviction — reproduced; join key one column short) → all fixed; G1 instrument itself needed two fixes before first valid run
- Residuals: SSE worker-pinning documented-not-rearchitected; per-head n divergence documented; N-1 cancel-sentinel channel (declined — protected)
- Suite: 2912 Python + 562 frontend

### v10 — minutes intelligence II (done, merged `b0cdc4e` 2026-09-02)
Spec: `specs/2026-09-01-gaffer-v10-minutes-design.md` (§Gates = G1/G2/G3 numbers, §Residuals) · Plan: `plans/2026-09-01-gaffer-v10.md`
- [x] The minutes model reaches the optimizer's own weights for the first time: bench slots, the reserve keeper and the vice priced by frailty in a two-pass solve, XI and captain pinned between passes so the hedge is priced against the man actually wearing the armband — **G3 +0.381 pts/week over the 21 autosub weeks**, and the reshaping is bench-only, which is the intended shape
- [x] `KEEPER_DNP` — the keeper's own denominator, fixed at G5 rather than left as a residual
- [x] Predicted-XI provider seam: the Fantasy Football Scout fetch becomes provider `ffs` with no behaviour change, RotoWire joins as `rotowire`, merged on the pessimism rule the module already applied within one source
- [x] F3a arm **withdrawn** on its pre-registered bar (+1.09% LL, −0.007 zeros) — measured, recorded, not shipped
- [x] `p_play` truth-table wiring documented and railed; the guard is a single short-circuit, so an absent *or uniform* `p_play` reproduces today's solve to the byte
- [x] G2 replay: identical arms, and predicted to be — `backtest.py` passes no `p_play`, so the replay cannot see §F1 at all and was demoted to a no-regression check before it ran; G3 is the gate that judged the feature
- Residuals: §F1's transfer-side reach waits for a sweep that can see `p_play`; a run whose scenario solves all fail serves an unweighted plan; what-if baselines are single-pass because `SolveState` is JSON and cannot carry a per-player dict (*v11*); `coherent_plan` appends a promoted captain to the bench after §F1b has ordered it; `captaincy_override` discards the frailty-weighted vice under league tilt
- Suite: 3047 Python + 562 frontend

### v10b — EO framing + season chip planner (done, merged `be87be9` 2026-09-02)
Spec: `specs/2026-09-01-gaffer-v10b-eo-chips-design.md` (§Gates = G1/G2) · Plan: `plans/2026-09-02-gaffer-v10b.md`
- [x] §F1 EO framing: top-10k EO beside league EO on the squad rows, a served captain sentence carrying the ±SE and the cover/attack reading, `most_captained` ingested as the fallback for the weeks the tier sample cannot cover, and an EO lens on the pitch (off by default)
- [x] §F2 season chip planner: the DGW/BGW detector this tree has never had, `GET /api/fixtures/outlook`, `data/chip_scenarios.toml` derived from the *published* fixture list inside `refresh-data`, and a Chips-tab Outlook segment carrying θ per week and the GW19 first-set expiry
- [x] `/api/chips/plan` carries θ at all for the first time: the router passed no thresholds and `ChipPlanRow` declared none, so it was computed and dropped — v9d's `odds_blend_weight` failure, repeated
- [x] No replay — nothing on the training or decision path moves, and on today's fixture list the scenario writer writes nothing, so both arms would be the same arm (recorded, not skipped)
- Pins: job kinds 12, config fields 48, routes 44 → 45 (two protected route-count pins moved under orchestrator authorization — the toll an absolute pin charges; **paid in v11**, which retired every absolute pin but one)
- [x] G2: adversarial review, fix-first, merge ritual
- Suite: 3130 Python + 591 frontend (G1)

### v11 — the UI trio (done, merged `57ef6c8` 2026-09-02)
Spec: `specs/2026-09-02-gaffer-v11-ui-design.md` (§Gates = G1/G2) · Plan: `plans/2026-09-02-gaffer-v11.md`
- [x] §F1 planner board: the solved horizon week by week — buys and sells with prices, hits and their cost, chip, and a bank trajectory the artifact never carried, derived at the router and blanked permanently by the first unpriced move; price warnings from `/api/prices/movers`, a finished endpoint the frontend had never once fetched; a prefill-and-switch handoff into the What-If lab that costs Planning's tabs their `defaultValue`
- [x] §F2 comparison deepen: most of it was already on the wire — `ComparePanel` already fetched the components and the fixture matrix — so the cycle's whole server-side contribution here is the field EO's **standard error**, which `routers/players.py` has looked up and dropped for two cycles
- [x] §F3 season dashboard: `season_summary` was already served, so no new endpoint; per-lane **win rates** added where the graded-counter rule lives rather than in the client, and `overall_rank` banked for the first time — a number that appeared nowhere in the tree
- [x] Route-pin restructure (spec §0): four files pinned the absolute path count, three of them protected; each becomes the by-name claim its own cycle is entitled to make, and the total lives in `test_v11_degradation.py` alone. Done in a cycle that adds no route, so every assertion keeps its verdict across the diff
- [x] No replay — the server-side diff is seven additive fields and the arithmetic that fills them; no solver call from any view
- Pins: job kinds 12, config fields 48, routes 45 → **45**
- Residuals: the bank trajectory re-does arithmetic the solver already did, because widening `plan_by_gw` means editing `advise.py`; `overall_rank` stays null on every already-banked row, because grades are banked and never re-derived; the explain payload (`routers/players.py`) still floors `p60` at 0.0 where the components payload now serves null — `_cell_or` reads every number on that model the same way and moving one alone is a change to a shipped view no rail asked for; ~~recharts draws a one-point series as nothing at all, so the season charts are blank rather than a dot for a season one gameweek old (the honest empty states carry the meaning, and `dot` is a per-series decision the next cycle can revisit)~~ (closed by holiday F-158: recharts 2.15 draws the lone point itself but filled white; `kit/series.ts` `dotFor` fills it in the series' own stroke on the four season charts)
- [x] G2 fix round: `p60` inherits `p_play`'s absent-not-zero convention; a double's xMins total blanks on any null leg; the What-If handoff prefills a horizon that reaches the week it carries and says the solve still starts now; the calibration-trend assertions wait on the trend's own fetch; the bench empty state counts totals rather than gameweeks; the terms-vs-`ep` caption compares like with like at a per-term tolerance; the chart series are keyed by code, not by name; a move too broken to parse blanks the bank the way an unpriced one does; each new view carries its own 390px test
- [x] G2: adversarial review (2 blockers, 6 importants) → fix round → re-verify (caught the I5 fix comparing two equal-by-construction numbers) → micro-round → merged `57ef6c8`, ritual clean. Suite 3193 + 655
- Suite: 3193 Python + 655 frontend (G1, after the fix round)

### v12 W1 — hygiene (done, gated 2026-09-02, tip `ef8c5f3`, on `main` with W2's merge `865f8dc`)
Spec: `specs/2026-09-01-gaffer-v12-program-design.md` (§1, §2 = the W1 gate) · Plan: `plans/2026-09-01-gaffer-v12-w1-hygiene.md`
- [x] §2.11 one atomic write: the spec said six copies of the temp-then-rename idiom and there were **twenty**, in three families — so the helper serves text, parquet-through-`store` and raw bytes, and nineteen of the twenty migrated. Two latent bugs fixed by construction: `presser_log` had no pid in its temp name, `understat` and `chip_scenarios` had no `finally`
- [x] §2.2 one set of EO constants: `differentials.py` held two of the three the spec said it exported and none of them in fractions; `TEMPLATE_EO` moved there rather than being found there, and this module's own two readers convert at the comparison because `league_eo` is a percent that gets served
- [x] §2.3 season-guarded field EO: the keyword has existed since v10b and was optional, and `routers/players.py` forgot it — recorded as a residual twice, closed here, at the cost of two protected pins that asserted the bare call
- [x] §2.4 rollover guard: `refresh` refuses on a mismatch and names both values and both keys; `/api/health` answers from the **banked** events snapshot, because that router is disk-only by contract, and `season_ok` is three-state so a cold clone is not an alarm
- [x] §2.5 `track_pens` refusal, on both shapes of degraded run — all gameweeks broken, and no gameweeks at all — and never when there is nothing banked to protect
- [x] §2.6 `top_n` in config — in the existing `[optimizer]`, not the spec's new `[solver]` (orchestrator ruling, so **W2 §3.4 and W5 §6.2 follow**), which makes it a *splatted* key: the field is named for the TOML key and the forgiving merge-over-default lives in the reader `build_pool` calls, because the splat validates nothing. Surfaced on Health with the caption that is the point of surfacing it, and the card clears the reader's cache so a config edit shows without a restart
- [x] §2.1 `gaffer backup` + the eighth plist: **`data/raw/field/` is in the archive and the spec did not put it there** — the EO *log* is under `data/live/`, the sampled top-10k *squads* are not, and they are the only bytes in this tree no command can rebuild. The archive is written through §2.11's `atomic_path` — a temp sibling, renamed in — so a full disk or a Ctrl-C leaves no truncated file for the next prune to keep
- [x] §2.7 `gaffer tidy`, honest about reclaiming 54 KB; the ~34 MB of timestamped API snapshots next door is out of the spec's scope and stayed out. It refuses a negative cutoff and refuses to run when `logs/` is absent — the stand-in for a project-root check, because "nothing to tidy" is what a clean tree also prints
- [x] §2.8 LAN write protection: one middleware and a keyword-only `create_app(token=)`, so every existing caller and test is untouched; 403 rather than 401; the token compared as bytes so a non-ASCII one is a refusal and not a 500; the QR carries `?token=` so a scanning phone can write
- [x] §2.9 the "as of" strip, mounted **once** in `AppShell` rather than six times in six hubs — which also covers `/league/rival/:id`, the route with no hub. Each of the five rows degrades on its own: a file that vanishes between the glob and the stat greys one cell rather than 500ing an endpoint every page calls
- [x] §2.10 `gaffer mcp`: six read tools, five of them the router's own function. `whatif` is not — `POST /api/whatif` returns a job id — so it wraps `solve_whatif`, importing from a protected module without editing it, and runs the route's own `_validate` first so a bad request is a sentence rather than a MILP infeasibility. `mcp==2.1.1`, fifteen new transitive deps, pydantic 2.13.4 → 2.13.5
- [x] Config-pin restructure: eight files pinned `len(fields(Config)) == 48`, seven protected — the same shape v10b hit with routes and v11 retired, and it had already cost v10 a designed config field. Each becomes the by-name claim its cycle is entitled to make; the total lives in `test_v12_w1_degradation.py` alone. The v9d `create_app()` source pin went the same way: it had forced `cli.ui` to spell one call as two branches to keep a grep matching
- [x] No replay — nothing on the training path moves, and the two decision-path edits are a config-backed default that falls back to the shipped value and a constant merge in a module whose own docstring says it annotates and never decides
- Pins: job kinds 12, config fields 48 → **53**, routes 45 → **46**
- Residuals: `journal.py` keeps its own `os.replace` (import-only this cycle, the one name the census rail carries beside `io.py`); the spec's `[solver]` section does not exist — `top_n` went in `[optimizer]` by ruling, and W2/W5 must read it there; ~34 MB of timestamped API snapshots under `data/raw/` accumulate unswept and are outside §2.7; the served rollover check reads disk rather than the API, so it cannot see a season FPL has published and this machine has not fetched; the gate's live-`refresh` box was the orchestrator's to run, because `refresh` writes into `data/` (run 2026-09-02: 1236 rows on a match, exit 1 with the two-key message on a mismatch)
- Suite: 3356 Python + 680 frontend (G1, implementer-measured)

### v12 W2 — mine what we have (done, gated 2026-09-02)
Spec: `specs/2026-09-01-gaffer-v12-program-design.md` §3 · Plan: `plans/2026-09-01-gaffer-v12-w2-mine.md`
- [x] §3.1 flag latency + §3.2 presser grading: `gaffer evaluate --flag-latency` / `--presser-grades`, both into `reports/evaluation.json`, both on Model → Quality with the empty state naming both numbers. Both filter to snapshots taken **before** their gameweek's deadline — the log stamps a snapshot with `next_unfinished_gw`, so a Saturday row carries a gameweek whose deadline is already gone
- [x] §3.3 EO trend at the gameweek grain, with `deadline_eo` on the explorer row and the captain frame; the day grain is not available and the plan's A4 says why in three measured parts
- [x] §3.4 price-timing term (three authorized line-groups in `milp.py`) — **ships on** by the pre-registered flip rule: with the term live (34 of the replay's transferred players carrying a fall probability) the K=3 replay was byte-identical to `main`, totals and hits. The first branch run was vacuous — the same-day freshness rule plus the 23:15 price bank means the term is live only ~22:15–00:00 UTC, so the scheduled Thursday `advise` never saw it; the advise plist now banks a reading first, and the web button is the recorded residual
- [x] §3.5 xG-per-shot head — **ships off.** The bucket-RMSE arm said keep (haulers 5.207 → 5.203, inside the 0.019 spread, every bucket inside its spread) and the season replay overturned it the same day: `[1874, 1834, 1799]` vs `main`'s `[1854, 1875, 1862]`, −28 on the mean with the seed spread tripled (75 vs 21), attributed by two isolation runs (price-only = identical; head-only = the −28). Lesson banked in the spec: a bucket rule with no replay half is under-specified. The final review also found the head was never built on the serving frame — flipped on, `advise` would have crashed — fixed with a train/serve equality test before any of this ran
- [x] W2 final review chain: four rounds; the last caught the serving-frame defect, the estimation-σ ensemble mixing two heads, deadline-day snapshots passing the pre-deadline filter (now a strictly-earlier date, whole-day lead), and the price cache surviving UTC midnight
- [x] **N2's first news verdict, after four cycles of "pending GW2 `data_checked`"** (`gaffer evaluate --news-shadow`, run by the orchestrator 2026-09-02): GW2, n=620 — Brier news **0.1276** vs flags **0.1191**, minutes MAE **13.29** vs **13.02**. **Flags are ahead on both.** One gameweek and one draw, so by CONVENTIONS §5 this is a residual and not a verdict on the news layer; it is banked here so the second gameweek has something to be compared against, and the direction is the one worth watching — the layer is not yet earning its place. The stale "pending GW2" lines at `:139` and `:148` are flipped to point here.
- [ ] **Data-gated:** flag latency — needs 14 snapshot days (3 banked on 2026-09-01) and one graded covered gameweek
- [x] **Data-gated:** presser grading — needs a `data_checked` gameweek with verdicts banked **before** its deadline. GW2 is checked and has none; GW3 is the first candidate (**met**: GW3 graded, v18c — the Data-gated table)
- [x] **Data-gated:** EO trend — needs a second gameweek in `field_eo_log.parquet` (one gameweek, one snapshot day on 2026-09-01) (**met**: GW3's scrape banked the second gameweek — the Data-gated table)
- Pins: routes 46, job kinds 12, config fields 53 (unchanged; `price_timing` and `xg_per_shot` are module readers, not fields)
- Suite: 3467 Python + 686 frontend at the gate

### v12 W3 — decide (done, gated 2026-09-02)
Spec: `specs/2026-09-01-gaffer-v12-program-design.md` §4 (§W3 gate = G1/G2/G3) · Plan: `plans/2026-09-01-gaffer-v12-w3-decide.md`
- [x] §4.1 `force_out`: the constraint the vocabulary was missing — v11's board carried a planned sell across as `ban`, which also forbade the buy-back and never credited the bank. Five refusals rather than a constraint that applies to nobody, and an LP-level regression guard: the built model is written out and compared byte for byte against a golden captured before the field existed
- [x] §4.2 θ is the only chip decision: the flat bar was consulted in exactly one live place, `wildcard_now_assessment`, in the same run that priced the same wildcard against θ three lines earlier. Both threshold factories now report *why* a bar is what it is, which a bare callable could not — served on every chip row and on the wildcard verdict, rendered as the one-character θ/flat marker with the sentence as its title
- [x] §4.3 top-3 distinct plans: no-good cuts in the MILP, `Plan.alternatives` on the artifact, tabs on the board. The gap is an **objective** gap (the frame the plans were chosen in) and it is **signed** — the recommendation carries the sweep's moves and an alternative does not, so an alternative can be ahead. The alternatives are solved under exactly the bundle the incumbent got, because a gap measured across two objectives is not a distance
- [x] §4.4 availability-aware sweep: a Bernoulli on `p_play` per scenario, from its own generator, with the normal drawn for every cell either way — so off is off to the byte and the two arms differ in the zeroing alone. **Built OFF behind `[scenarios] draw_availability`, switched ON by the captain-support gate** (60.0 → 52.5 on the GW3 board, drop 7.5 ≤ 10, 40/40 scenarios both arms; one board, one seed — and the replay is blind to this lever, so the live board is where it shows). **Narrows a protected v10 rail** (T10-A pinned that the sweep never sees `p_play`; the claim it needed was that no scenario is *solved* under §F1's weights)
- [x] §4.5 chip pairs and a real free hit: WC+BB as one option, **data-gated** — no `data/chip_scenarios.toml` means no pair row, and today no machine has one. The free hit was already a re-solve; what was wrong was solving it from today's squad and bank rather than from the baseline's own week, and not crediting the hits the chip saves. `GwPlan` now carries the bank the MILP has always solved for and thrown away
- [x] §4.6 DGW captain: the disclaimed ranking number was `ep_matrix`'s best-single-fixture `p_haul`, printed under `P(2+ returns)`; the ceiling is now the gameweek's own point distribution, which `uncertainty.bands_by_player_gw` has computed since v8g. `ep_matrix` untouched — it is on the training path
- [x] The suite's absolute config-field count moved to `test_v12_w3_degradation.py` (orchestrator ruling): one number every key-adding cycle must move belongs in the newest cycle's file, and W1 keeps the by-name claim about its own five keys. The route total stayed where v11 put it, because W3 adds no route
- [x] Gate: 2025-26 gated replay, seeds 20260901–03, both sides in the main tree with `config.toml` byte-identical (`price_timing = false` pinned, `xg_per_shot = false`, `draw_availability = false`): `main` `[1854, 1875, 1862]` mean 1863.7 spread 21, hits mean 16.0; branch `[1798, 1917, 1872]` mean 1862.3 spread **119**, hits mean 13.3 — **−1.3 on the mean, hits down: passes**, and the lever was exactly the pre-registered one (the free hit fires in both halves instead of once at GW33, because §4.5's hits credit lifts it over the floor). The spread is the caveat: K=3 cannot say whether the earlier free hit is worth anything, only that the mean did not move. §4.4's support check passed (above). The whole-W3 review found §4.6 silently undelivered — the banding call got a frame with no `ep`, a source-spelling test pinned it — fixed before the gate closed
- Pins: job kinds 12 → 12, routes 46 → 46, config fields **+2** (`alt_plan_max_gap`, `draw_availability`) — 53 → 55
- Data-gated: `wildcard+bboost` needs `data/chip_scenarios.toml` to carry a `[dgw]` entry — the writer refuses to create one while every published gameweek has ten fixtures, so this unblocks at the first real rearrangement
- Residuals: the alternatives are not re-scored under the incumbent's own `_decision_scales`, so a small `gap` of either sign can be two coefficient sets rather than two plans (named on `Plan.gap` and in the board's caption, fixed in neither); `raw_optimum_agrees` reads False more often with the availability draw on, because the sweep now models a risk the raw solve does not — information rather than instability, and the README says so; the free hit still excludes horizon effects (pricing them needs a two-branch horizon solve); alternatives cost one MILP solve each on every weekly advise run, up to four when `p_play` is informative
- Suite: 3614 Python (the worktree measured 3604 + 10 built-asset skips) + 706 frontend at the merge (G1 was 3588 + 703 at `ff2fa0e`)

### v12 W4 — field (done, gated 2026-09-03, merged `e0bdf79`)
Spec: `specs/2026-09-01-gaffer-v12-program-design.md` §5 · Plan: `plans/2026-09-01-gaffer-v12-w4-field.md` (21 tasks; one STOP, T17 `set_pieces.py`) · Errata: the plan was audited against `f903959` before Task 1 and every stale line number, pin and dead claim recorded there rather than discovered mid-task
- [x] §5.1 FPL-Core-Insights collector: `gaffer core-insights` (+ `--refresh N`), a ninth plist at 06:30/18:30, and a Model → Health card per table. Paths are **enumerated from the recursive git tree**, not built from a template, because the archive publishes two layouts (2024-2025 nests by table, the two newer seasons by gameweek) and `players.csv`/`teams.csv` exist at the season root *and* inside every `GW<n>` folder — shallowest wins, or a season's element map would be GW1's snapshot. `By Tournament` is never walked: `By Gameweek` already carries every tournament, so walking both would double-count a cup tie. Cache under `data/raw/core_insights/`: a finished gameweek is fetched once, a gameweek with any unfinished fixture (or no cached fixture list) is re-fetched every run, and a failed re-fetch keeps the previous copy
- [x] §5.2 two minutes arms (`role_wb_share`, `density_pub_7d`) built on **both seams** — training frame and serving frame, by the same two builders — and fed to no head until the gate ran. It has now run (2026-09-03): **`role` ships ON**, so `ROLE_FEATURES` is inside `MINUTES_FEATURES` and takes effect on the next `gaffer train`; **`density` is withdrawn** and stays built on both seams and fed to no head. Neither is a `[model]` flag, and no replay has a lever for either: while they were being *measured* each arm was a process-local composition of `MINUTES_FEATURES` inside `scripts/v12_w4_arms.py`, exactly as `scripts/v10_shrunk_arm.py` does it, so the W4 no-regression replay paid only for the two builders running on every frame. The flip is a source change to `MINUTES_FEATURES` rather than a flag, so a future replay's control and branch both carry it. **The arm rule names both halves** (W2's lesson): keep only if the starters-slice `p_start` log-loss improves ≥ 1% relative against *that run's own control* with zeros RMSE no worse by more than 0.005 (`v12_w4_arms.py`) **and** the mean points delta over weeks an autosub actually fired is ≥ 0 (`v12_w4_autosub_cf.py`). Either half failing is a withdrawal; `train_covered == 0` is neither, and both drivers exit rather than print a number. Both run on a shifted window (train ≤ idx 2, test idx 3) because the archive's earliest season is the shipped benchmark's *test* season
- [x] §5.3 field-rank simulation and the League hub's Field panel: `P(green arrow)` against 300 synthetic managers drawn from `deadline_eo`, everybody scored off one shared matrix of drawn player weeks, green defined against the population's own median. Four findings the reviews forced into the model: the EO sample is the **previous** gameweek's (`eo_gw = plan gw − 1`, named on the panel — a scrape cannot bank the plan week before its deadline); an EO above 1 is an **armband, not a clamp** (two Bernoullis, `min(eo,1)` and `eo−1` — clamping threw away 1.15 of the live GW2 log's 13.48 ownership units, all of it the crowd's captain); the element axis is the **union** of the EO table and my own squad, because a genuine differential is routinely absent from a sample that only counts players a sampled entry started; and the population is drawn **8 times and averaged**, because which 300 managers were drawn was the larger noise term (the exchangeability check went from 0.427–0.585 over sixty seeds to 0.471–0.538). `P(top-10k)` and the overall-rank response ship as named empty states
- [x] §5.4 set-piece overrides in TOML (no YAML parser in this project), the one protected edit (`set_pieces.py`: the `pen_table` hook **and** the module docstring that claimed no I/O, written together), and the "manual" badge on the row and in the explain panel. **Listing a club's queue demotes the teammates it leaves out** (orchestrator ruling 2026-09-03), resolved by `team_code` off the frame and never by the decorative club header; an empty list demotes nobody. **Only penalties reach EP** — corners and free kicks change the served order and nothing else. The explain panel's header now prints the player's `code`, which is what makes the file writable at all
- [x] §5.2 arm verdicts, run 2026-09-03 on the shifted window (train ≤ idx 2, test idx 3) after `gaffer core-insights` collected 2024-25, 2025-26 and 2026-27. Half (a), `scripts/v12_w4_arms.py`, 18555 zeros rows and 7815 starter rows: baseline starters `p_start` log-loss **0.43723** / zeros **0.917**; `role` **0.42889** (−1.907% relative) / zeros **0.919** (+0.002) — clears both guards; `density` **0.43584** (−0.318%) / zeros **0.923** (+0.006) — fails both. Half (b), `scripts/v12_w4_autosub_cf.py`, over the **15 of 38** weeks an autosub fired: role **+0.133** mean points, density **+0.333** — both pass. Under the pre-registered two-half rule: **role KEPT, density WITHDRAWN** (half (b) passing does not rescue an arm that failed half (a)). **Caveat, recorded and outside the rule:** over all 38 weeks the mean deltas are **−0.211** (role) and **−0.895** (density); role picked a different XI in 23 weeks and a different bench in 29. Half (b) was pre-registered on the autosub weeks and is read as pre-registered, but the next cycle re-measuring these arms should start here. **The no-regression replay above was run with both arms off**, as pre-registered — the merge ships `role` on, and the decision-path evidence for that flip is the counterfactual, not the replay
- [x] **Data-gated:** §5.3 `P(top-10k)` — needs a top-10k weekly score threshold series. None exists: `build-history` writes player and fixture tables only, `data/live/events.parquet` carries no scores, and the archive's `gameweek_summaries.csv` has `average_entry_score` and `highest_score` but no tier threshold. Unblocks with a new scrape of the top-10k standings' weekly points, or 38 weeks of banking the field sample's own realised scores — closed by holiday F-4 (the scrape) and F-6 (the row)
- [ ] **Data-gated:** §5.3 expected overall-rank change — needs 5 graded gameweeks carrying both `my_points` and `overall_rank` in `reports/decision_ledger.json`. Two gameweeks are graded today (GW1, GW2) but **only one of them carries both**: GW1's `overall_rank` is `None`, so the pair count is 1 and the panel reads `1 of 5 graded gameweeks`. The row needs both halves, and a graded week is not automatically a usable one (2 of 5 on 2026-09-14, GW2 and GW3: `docs/GUIDE.md` §12.2)
- [x] **Data-gated:** §5.1 Elo for 2026-27 — needs the publisher to fill in the archive's `elo` column for the current season; it is blank today in `teams.csv` and on every fixture row, so `elo.parquet` is legitimately empty and the health card says so (filled: `docs/GUIDE.md` §12.2, "`data/core_insights/2026-27/elo.parquet` has rows")
- Pins: routes 46 → 46, job kinds 12 → 12, config fields 55 → **55** — W4 adds no `Config` field, no route and no job kind (the collector is a CLI command and a plist; the health card and the Field panel are additive fields on `Health` and `LeagueSimData`)
- Gate (pre-registered before any run, CONVENTIONS §1/§6): replay control re-run at `f903959` with `price_timing = false` pinned, `xg_per_shot = false`, `draw_availability = true`, no `data/set_pieces.toml` on either side and `config.toml` byte-identical — `[1798, 1917, 1872]` mean 1862.3 spread 119, seeds 20260901–03. **Expected branch delta: exactly zero on every seed**, because W4 adds no flag the replay reads; a non-zero delta points at a builder reordering rows, `feature_columns()`'s new tail leaking into strip-and-re-derive, or a stray override file. Arm and autosub-counterfactual runs are separate, on the shifted window, and are not comparable to the no-regression replay. **Results:** branch at `7f1bf89` (arms off) `[1798, 1917, 1872]`, hits `[15, 12, 13]` both sides — **exactly zero, as pre-registered**. **Post-hoc, pre-registered read before the run:** the branch tip with `role` in `MINUTES_FEATURES` replayed `[1813, 1847, 1846]` mean 1835.3 spread 34 — paired +15 / −70 / −26, mean −27. The read required *every* seed worse **and** the mean worse by more than 5 to send the flip back; only the second holds, so **the flip stands**, with the honest note that this is the second time in the program a head-metric gain has not shown up as season points (§3.5 was the first). Next measurement, not in this program: a K=10 role-on-vs-off replay; negative beyond its own spread withdraws the arm
- Suite: **3854 Python + 726 frontend at the merge** `e0bdf79` (the worktree measured 3841 / 13 built-asset skips + 723 / 4), tsc clean; pins 46 / 12 / 55 on the merge; security ritual clean

### v12 W5 — interface (done, gated 2026-09-03, merged `470234e`)
Spec: §6 · Plan: `plans/2026-09-01-gaffer-v12-w5-interface.md` (16 tasks incl. Task 0 preflight; one STOP, T3 `tests/test_v11_degradation.py`; `[solver]` grep is a stop condition — there is no such section) · Errata: the plan was audited against `5bb7d0e` before Task 1 and every stale line number, pin and dead claim recorded there rather than discovered mid-task
- [x] §6.1 tab state in the URL: one `kit/useTabParam` hook across the four hubs that have tabs (Model, Players, League, Planning — Live and This Week have none), `replace: true` so a tab strip is not a history trail, other query parameters preserved, and an **unknown `?tab=` opens the hub's default** because Radix renders a root matching no `Content` as a blank panel with no error. Planning was already controlled (v11 A6) and only swapped its `useState`, so the board's "Try these changes" handoff moves the URL too
- [x] §6.2 Settings tab over `GET/POST /api/settings`, writing `config.local.toml` and never `config.toml`. The overlay merges over the base **per table, per key, and one level further in** where both sides are tables (a partial `top_n` keeps the positions it did not name), through one `_raw_with_overlay` that `load_config` **and all four module-level readers** go through — `price_timing`, `xg_per_shot`, `optimizer_top_n`, `lineup_providers` — because an overlay only the loader honoured would be a switch that saves and changes nothing. An unknown key in the two splatted sections (`[optimizer]`, `[data]`) is dropped with a printed line, exempting `NON_FIELD_OPTIMIZER_KEYS`, because the splat's `TypeError` is swallowed by `serving_config` into `Config(entry_id=0, league_id=0)`. Nine whitelisted keys in `web/settings_keys.py`, each declaring **how to read itself** (`source="config"` or a lazily imported `"reader"`), which is what keeps `price_timing` — not a `Config` field and never becoming one — from being silently dropped by a `fields(Config)` liveness check. Registry defaults as they really are: `draw_availability` **True**, `price_timing` true, `alt_plan_max_gap` 2.0 (`xg_per_shot` is not in the whitelist — it is a `[model]` training flag, not one of the spec's nine). A save clears all three serve-time caches keyed on the file (`serving_config`, `optimizer_top_n`, `owned_price_falls`); a non-finite float is refused rather than written, since `tomli_w` writes a bare `nan` that `tomllib` reads straight back into the objective
- [x] §6.3 Players → Watchlist: the list view is the only surface that *writes* a `note`, and after the review's I4 it is the only one that can — `WatchRequest.note` is a tri-state (omitted keeps the row's note and star date, `''` clears, text sets) and the explorer's ☆ posts `{ code }`, so a star from a second tab, a second device or a stale star column no longer wipes a sentence. A failed watchlist GET leaves the explorer's star column disabled rather than drawing hollow stars that can post. Enter saves; the date is labelled "noted" and the caveat says why. `captain_note` on This Week needed **no server change** — it has been inside `AdviceLatest.advice` (`dict[str, Any]`) since v4d; one optional field on the hand-written `Advice` interface and one span, rendered on truthiness because the field is absent on every run banked before the read existed and null on every run where the armband did not move (`captaincy_note`'s own `""` branch is unreachable: `advise.py` calls it only inside `if override is not None`, and `captaincy_override` returns `None` in exactly the two cases that would produce it)
- [x] §6.4 frozen projections: every advise run writes `reports/projections/<season>-gw<N>-<stamp>.parquet` through `artifacts.save_solve_state` (unprotected, one call site, on the advise path — `advise.py` did not move), read back under `journal.latest_run_per_gw`'s own **strict** rule, and named on the Review row. `projection_post_deadline` has **two** causes and both are said out loud: every run late, or no recorded deadline at all (the ordinary state once `ADVICE_HISTORY_KEEP` has pruned the payload)
- [x] §6.5 "why this move": a per-week trace on `/api/plan/{gw}` and a disclosure on the board. It lives in `src/gaffer/trace.py`, **not** in `_decision_scales`' neighbourhood as the spec put it — that function computes autosub frailty weights between two solves and never sees a transfer, a price or a hit, and an accounting function inside the module that builds the objective is one refactor away from being read by it. `optimize/**` and `advise.py` are untouched, and the guarantee is an import-isolation test over `advise.py`, `backtest.py` and every module under `optimize/`, which is stronger than the byte-identity check the spec asked for. `ft_use_penalty` and the terminal bank value are charged on the orchestrator's ruling (an omitted charge flatters the move); the XI/captain/vice weightings and the bench seats are **named as unattributed** in the caption and the `WeekTrace` docstring. Plan A only, said under the strip. A term the objective never carried prints absent, never zero
- [x] §6.6 `types.ts` generation — **as a split, not a rewrite**: 30 exports have no pydantic source, 24 more are renames — 13 of them the `Data` suffixes that predate this cycle — and 11 models are narrowed by hand, so a generator that overwrote `types.ts` would delete a third of the file and stop every `advice.captain.name` in the tree from compiling. `scripts/gen_types.py` → `frontend/src/schemas.json` (pytest-diffed); `types.generated.ts` compiled from it by `json-schema-to-typescript` **16.0.0, pinned with no caret**, called as a library from vitest (no network, no subprocess); `types.ts` keeps the hand-written half and re-exports the generated one, so no import in the tree changed. Three guards: disjoint export sets, every previously-imported name still present, exactly one narrowing per `Wire` model
- [ ] **Data-gated:** §6.5 the trace's price-timing charge shows a number — unblocked when `[optimizer] price_timing` is on **and** the nightly price log has run long enough for `owned_price_falls` to return a row per owned player (W2 §3.4). Until then the week prints the reason rather than a zero
- [x] **Data-gated:** §6.4 a Review row names its projection snapshot — unblocked at the first gameweek graded after v12 W5 merges. Grades are banked and never re-derived, so the column fills forward only and every row already in the ledger keeps `null` (**met**: GW3's review row names its snapshot — the Data-gated table)
- Pins: routes 46 → **47** (`/api/settings`, GET and POST on one path key — the one new route this cycle, and the STOP that moved v11's absolute pin), job kinds 12 → 12, config fields 55 → **55** (`config.local.toml` is a loader change; a settings *file* is not a settings *field*)
- Residuals: the trace's price-timing charge is read from tonight's price log rather than from the solve, and the `[optimizer] price_timing` switch is read the same way, so flipping it in Settings changes what the board says about a plan already on disk — both week notes are therefore present tense and neither claims anything about the solve (freezing either means writing it into the solve state from `advise.py`, which is protected, for a decoration); the trace does not attribute the squad-side terms, so its lines do not sum to the week's xPts and the caption says so; `projection_snapshot` fills forward only; `reports/projections/` is never pruned (~6–12 MB a season, gitignored, a future `gaffer tidy` target); the watchlist's `set_at` is reset by every *note* save because the store writes the note and the timestamp together (a bare star touches neither, since the note tri-state landed), so there is still no field holding when the star went on; **the decision ledger has no season key**, so after a rollover a GW-N row could name last season's GW-N snapshot — the snapshot reader is season-guarded, the ledger is not; the split deleted 113 hand-written interfaces and recovered 119 of 891 field sentences from `schemas.py`'s attribute docstrings, so the client-side commentary on those interfaces is gone and the follow-up is to move the sentences worth keeping into `schemas.py`
- Carry-in from W2/W3, still open: ~~the web advise button does not bank a same-day price reading (the plist does) — a Settings/Health surface could say so~~ (closed by holiday F-3); the chip pair's Try-it card has no What-If arm (`docs/superpowers/specs/2026-10-14-whatif-chip-arm-design.md`, holiday F-36 and F-50); ~~`threshold_source` is served but rendered nowhere~~ (closed by v19g, `docs/GUIDE.md` §11)
- Suite after the whole-W5 review's fixes: **4040 Python (4027 passed, 13 skipped) + 796 frontend (792 passed, 4 skipped, 79 files)**, tsc clean; pins 47 / 12 / 55
- [x] G2/G3: whole-W5 review FIX-FIRST (0 Critical / 4 Important / 7 Minor) → ten-commit fix round → re-verify caught one regression the fixes introduced (a blanket mock answering `/api/review` with the wrong payload — an unhandled rejection the suite exits 0 through) and the overlay guard's narrow case → closed in two more; gate at `0ffa6cf`, no replay as pre-registered, the manual six-hub pass deferred to the live spot-checks and said so; ff-merged `470234e`, ritual clean. Suite at the merge: 4042 Python + 795 frontend (+1 skipped), tsc clean; pins 47 / 12 / 55. `W5_TIP` pinned at the program close

### v12 program — closed 2026-09-03; standing lessons banked (for the next spec)
- Replay levers live in `config.toml`: the backtest refits through `train_all → attacking_features()`, so `[model]` flags and `[optimizer] price_timing` decide what a replay measures — pin both sides, state the values
- An arm rule needs both halves pre-registered (bucket metric and replay); the outcome measure decides. §3.5's keep was overturned by a −28 replay the same day
- A "no diff" is evidence only when the lever was verified live (the first §3.4 replay was vacuous: stale price log → empty table)
- Freshness keyed to the UTC date + a 23:15 bank = a term live ~22:15–00:00 UTC; the scheduled job that consumes it must bank first
- Rails scoped "since main" break on the next workstream — pin audit rails to their own range; one absolute pin per counted thing, moved by each cycle that moves the count
- Source-spelling tests (`"…" in src`) pin the bug when the spelling is the bug; every one needs a behavioural sibling or a stated call-shape reason (§4.6 shipped undelivered behind one)
- A plan written before the previous workstream merged carries stale line numbers and stale code blocks — audit it against the tree first (W3's errata caught a `kw` dict that would have deleted W2's term, a D1 block that reverted W1's EO fix, and a golden LP that read the live price log)
- A shipped arm turns its own driver's lever guard into a false alarm — compose arms as additions to the shipped list and tell "already shipped" apart from "disconnected"
- Every untracked replay input is config: with `role` in `MINUTES_FEATURES` the backtest reads `data/core_insights/`, so the pinned set a write-up states now includes the archive's presence, seasons and collection date (CONVENTIONS §1)
- Twice now a head-metric gain has not shown up as replay points (§3.5 xG-per-shot, §5.2 role); a pre-registered read decides, but the next arm rule should carry a K≥5 replay half of its own
- A pin reached through a constant slips a regex rail: W5 wrote `== CONFIG_FIELDS_AT_BASE` and the W1 rail that forbids a second absolute `Config` pin passed. One absolute pin per counted thing means one — a by-absence claim is what a later cycle owes
- "Documented, not prevented" is a finding, not a residual: the watchlist note wipe had a UI caveat and a sentence in three docs, and one unguarded path (a failed GET drawing hollow stars) made it live. Where the fix is a tri-state on the wire, ship the tri-state
- A present-tense read must be described in the present tense: the trace read today's `price_timing` and tonight's log and its note spoke of the solve. When freezing the input needs a protected file, make the sentence honest and record the gap
- Blanket test mocks (`mockResolvedValue` answering every route) are where dead `?? []` guards come from and where removing them bites: type the mock as the model, route it by path, and read vitest's "unhandled errors" line as a failure — the suite exits 0 through it
- Never `--amend`, reset, rebase, stash or restore in a worktree other agents commit to; stage-and-commit in one command; accept blurred attribution and reconcile by content
- An agent that stalls mid-task leaves its work in `git status`; a paused program needs its HEAD, its dirty files and the one thing possibly missing written down before the connection drops

### Hotfix 2026-09-04 — the free-transfer rule (done, `3c39048`)
- [x] FPL's rule: a wildcard or free hit week carries the FT count over
  **unchanged** — the chip consumes nothing and the week accrues nothing (2
  saved FTs into the chip are 2 saved FTs after it). Gaffer banked the +1, so
  entry 2210493's GW2 wildcard read as 2 FTs for GW3 against FPL's 1, and the
  GW3 board was priced a hit short.
- [x] Four sites now agree: `compute_free_transfers` (live count), the MILP's
  wildcard week (`ftv <= prev_ft`, was `prev_ft + 1`), the backtest's FT
  bookkeeping, the plan trace's `ft_after`.
- [x] Priced consequence: a wildcard that fixes nothing costs exactly
  `ft_value` (the forgone accrual). `WC_BAND` floor is −1.5; the two chip
  tests and the sanity rail that said "never negative" carry that exception
  for the wildcard only.
- [x] Tests: entry (wildcard, free hit, two-banked, accrual resumes), MILP
  (a hit in the week after a wildcard), backtest carry-over, trace. Suite
  4044 / rails 469. Protected-file diff authorized by the user's request:
  `optimize/milp.py`, `optimize/chips.py` (comment only).
- Residual: the deterministic GW3 re-solve still wanted all four moves at
  three hits, 1.2 objective points ahead of the one-hit plan over three weeks
  — inside noise, and the motivating case for the transfer-appetite feature.

### v13 — the transfer ladder (done, merged `8fddb0b` 2026-09-04)
- [x] `[optimizer] max_hits` (default 2) and `max_transfers` (default 15 =
  no cap), validated 0..15, on the Settings whitelist; obeyed by the weekly
  advice, its sweep, alternatives, chip table, the What-If baseline, drafts
  and the season replay. `SolveInput.max_transfers`; golden LP unchanged.
- [x] `gaffer/ladder.py`: bank / 0 / 1 / 2 / 3-hit rungs (+ `open`) off the
  saved board, scored on 2,000 shared outcome-noise draws (unclipped),
  `p_beats_bank` / `p_beats_top` / `p_best`, `vs_below`, horizon hit cost,
  caps read from the live config, dropped-rung and NaN robustness; built at
  the end of every `advise`; `GET/POST /api/ladder`.
- [x] `LadderCard` on This Week and What-If; cap highlight, muted beyond
  the cap, expand for the squad and "what the last hit bought", rebuild,
  cap selects writing `config.local.toml`; the moves card's cap line;
  `max_transfers` in the What-If panel.
- [x] Reviews: core (10 findings, all fixed in `91e54fb`), final (blocker:
  live caps; fixed in `83fb025`). Pins 48 / 12 / 57.
- [ ] §6 informational replay: 2-hit cap vs none, K=3 (`scripts/replay_pair.sh`
  needs a config-driven pair now that the branch is merged).
- [ ] Live spot-checks: GUIDE §12.1 (v13 block).
- Finding banked for the next model cycle: on the GW3 board the objective
  rises with hits while raw XI points fall — decay, the chase tilt and the
  bench/FT/ITB terms buy the hits, not the players' forecasts.

Spec `2026-09-04-gaffer-v13-transfer-ladder-design.md`, plan
`2026-09-04-gaffer-v13-transfer-ladder.md`.

### v14 — the dark ledger (done, merged `40d4dcd` 2026-09-05)
Design language only: no route, no schema, no number, no backend line. Decided
with the visual companion on 2026-09-04 and spec'd in `bb6ae40`
(`specs/2026-09-04-gaffer-v14-ui-ledger-design.md`); planned in `7e4f7e2`;
branch `v14-ledger` off `main` at `bb6ae40`, 15 commits.
- [x] Tokens (`theme.css`): surfaces base/raised/input/border/divider, four
  text weights, `up`/`down`/`warn`/`accent`/`accent-text` each with a 14%
  tint, the position hues, `turf` + `turf-line`, `--radius-chip` 2px /
  `--radius-ctl` 3px, `.tn` tabular figures, `.label` 10px, 13px base, accent
  focus ring; the light theme re-declares every name.
- [x] Kit primitives: `Button`/`buttonClass`, `Segmented`/`segmentClass`,
  `Chip` (up/down/warn/neutral), `Bar`, `Callout` (note/warn/error),
  `StatRow`, the shared `table.ts` / `tabs.ts` / `field.ts` / `series.ts`
  constants, `TONE_CLASS`, `difficultyTone`; `Badge` kept as a one-cycle
  alias of `Chip`.
- [x] Kit restyle: part A — `Card` renders as Section and is exported under
  both names, `Stat` with unit/context/meter, `PageHeader`, `EmptyState`,
  `Skeleton`, `Toast`, `JobLog`, `JobButton`; part B — `DataTable` on the
  table constants with a selected row, `ExplainModal`, `FreshnessStrip`,
  `ThemeToggle` as a Segmented, `PosBadge`, `PlayerName`, `ThresholdBar`,
  `Sparkline`.
- [x] The five reworks: nav with lucide icons and an accent bar; This Week's
  tiles, banner, buttons and toggles; the pitch on muted turf with 92px
  tiles, C/V tags, tinted fixture chips and the EO lens as a background tint;
  moves, ladder and sensitivity on the one table style with chips, bars and
  the horizon cost in `down`; buttons, toggles, tabs and inputs in every hub.
- [x] Sweep in two passes (This Week + Planning; Players, League, Live,
  Model with one grey chart palette), then `kit/tokens.test.ts` pinning the
  mechanical rules, and the retirement of `--color-card`, `--color-info`,
  `--radius-card`, `.num` and `difficultyBackground`. A late fix put the
  League race chart's "you" line in text colour on top with the field in one
  faint grey, the standings' accent-tinted row serving as the legend.
- [x] Gate: headless screenshots of the six hubs in both themes after the
  kit, the reworks and the sweep, shown to the user on the visual companion —
  the kit stage approved on the way through, the final set approved at the
  merge. No replay; there is no number in this cycle to gate on.
- [x] `lucide-react` ^1.41.0 added. Frontend suite 814 → **866 passed, 1
  skipped, 87 files**; `tsc` clean at every commit. Python untouched, 4110.
  Pins 48 / 12 / 57.
- Rulings taken while implementing (the plan's R1–R12, each the
  orchestrator's to overturn):
  - R1 the 2px/3px radii ship as `--radius-chip` / `--radius-ctl`, because
    Tailwind v4 already owns `rounded-s-*`.
  - R2 `FreshnessStrip` had been emitting classes no token defined; its three
    ages are now muted / `warn` / `down`.
  - R3 the pitch tile's second line is `TEAM · xPts`, which is what it has
    always printed; the kickoff moves into the chip's `title`.
  - R4 errors are stated in `down` ink in a `down`-tinted callout — the one
    use of `down` that is not a direction.
  - R5 the old `info`-bar notices are information, so grey bar on the raised
    surface; blue never carries data.
  - R6 every multi-series chart draws from one grey `SERIES_COLOURS`, "you"
    first and brightest; position hues are identity, not series.
  - R7 `Badge variant="info"` becomes `Chip tone="neutral"`; availability
    doubt moves from negative to `warn`.
  - R8 the bar track is drawn in `border`, not `raised`, or it vanishes
    inside a hovered row.
  - R9 the active position filter is accent text, not the position's hue;
    the one `Players.test.tsx` assertion was rewritten.
  - R10 the headless shell needs `--blink-settings=preferredColorScheme=0`
    for the dark capture; `--force-dark-mode` is a no-op (probed).
  - R11 the retired names lived on as literal aliases for the branch and
    were removed in the sweep task; `sage`/`rust` stay declared and unused.
  - R12 `Card` keeps its name over the Section rendering (100 call sites);
    `Badge` stays exported as a thin alias of `Chip`.
- [x] Open for a later cycle, flagged by the final screenshots: the light
  theme's turf (`#2f6b45`, the spec's own value) reads more saturated than
  the mockup. (`EmptyState`'s bare `<code>` closed in holiday F-11.) (Ruled
  by holiday F-48: kept as the spec's value by default; `docs/GUIDE.md`
  §12.4 strikes it.)

Plan `2026-09-05-gaffer-v14-ui-ledger.md`.

## Operational / housekeeping
- [x] Untrack `reports/` artifacts + `.claude/`; gitignore both (`31dc239`)
- [x] Set odds API key in `config.toml` `[odds]` (done 2026-08-25; G3 live spot-check recorded in v4b spec §13)
- [x] `./scripts/install_automation.sh --status` reads the install box in one command: each `com.gaffer.*` job as loaded, unloaded (copied but not loaded) or missing (never copied), with its next fire in local time from `scripts/automation_status.py`. Read-only: it calls `launchctl list` and nothing else (holiday F-5)

## Explicitly rejected (don't re-add)
- Price-change chasing · per-player finishing multipliers · big horizon extension · fabricated "EO thresholds"
