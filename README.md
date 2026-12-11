# Football Intelligence V4

Rob's Over 2.5 (3+ goals) and BTTS fixture analysis, running unattended on GitHub Actions with the locked V4 model.

## How it runs (on demand only, since 11 Dec 2026)
Nothing runs on a schedule and nothing is emailed. When Rob asks, a run is started by hand (Actions tab -> Run workflow, or from a
Claude session): `download-only` refreshes fixtures and results from API-Football into the database on branch `data`; `midweek`,
`weekend`, `range START END` or `review` also run the V4.1 model and commit the reports. Cards (V4.1 Overs and V5 Castles) are made
on request in a Claude session from that database.

## One-time setup
1. Settings -> Secrets and variables -> Actions -> New repository secret: name `APISPORTS_KEY`, value = your API-Sports key.
2. Actions tab -> "Football Intelligence V4" -> Run workflow -> mode `download-only` once. The branch `data` appears when it finishes.

## Run it by hand
Actions tab -> Run workflow -> mode `midweek`, `weekend` or `review`.

## Files
- `run_v4.py` orchestrator (midweek, weekend, range, review); `analyse_fixtures.py`, `report_v4.py` the production analysis and report.
- `bands_model.pkl`, `btts_model.pkl` the locked models (scikit-learn 1.8.0).
- `config/model_config.json` the exact current model (V4.1); `config/competitions.json` Rob's 14 leagues; `config/schedules.json` the schedule.
- `config/benchmarks.json` the one benchmark every report quotes, written by `benchmarks.py` each Monday review.
- `castles.py` V5 Castles: the Under 2.5 lane (castle sides), cards in `reports/castles/`, tracker in `data/castles/` (display and tracking only).
- `docs/methodology.md` the method, `docs/backtest_baseline.md` the backtest tables, `docs/changelog.md` the history, `docs/research/` research records, `docs/research_policy.md` the rules for any change.
- `data/predictions/predictions_log.csv` the only pre-match prediction record; `data/results/results_log.csv` the scored results.
- `seed/football.db` a starting database, used only if branch `data` is ever missing.

Bookmaker odds are never used for selection. The API key is never stored in this repository.
