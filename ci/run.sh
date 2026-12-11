#!/usr/bin/env bash
# ci/run.sh  -  the whole GitHub Actions job for Football Intelligence V4.1. The workflow file only calls this script,
# so every change to the pipeline is an ordinary file upload; .github/workflows/football.yml never needs editing again.
#
# Inputs (environment, set by the workflow):
#   GH_EVENT      github.event_name          schedule | workflow_dispatch
#   GH_SCHEDULE   github.event.schedule      the cron string that fired, when scheduled
#   MODE_INPUT    github.event.inputs.mode   review | midweek | weekend | range | download-only, when run by hand
#   APISPORTS_KEY secret for download.py
#   GITHUB_TOKEN, GITHUB_REPOSITORY, GITHUB_SHA  provided by Actions
#
# Schedule slots (Europe/London targets): Monday 08:30 review, Monday 12:30 midweek, Friday 07:00 weekend.
# GitHub cron is UTC only, so each slot has a GMT entry and a BST entry in the workflow; this script runs the one that
# matches today's London clock and skips the other.
set -u
cd "$(dirname "$0")/.."

CLOCK=$(TZ=Europe/London date +%Z)
MODE=""
case "${GH_EVENT:-}:${GH_SCHEDULE:-}:$CLOCK" in
  schedule:"30 8 * * 1":GMT  | schedule:"30 7 * * 1":BST)  MODE=review ;;
  schedule:"30 12 * * 1":GMT | schedule:"30 11 * * 1":BST) MODE=midweek ;;
  schedule:"0 7 * * 5":GMT   | schedule:"0 6 * * 5":BST)   MODE=weekend ;;
  schedule:*) echo "Cron '${GH_SCHEDULE:-}' is the wrong DST variant for a $CLOCK clock; nothing to do."; exit 0 ;;
  *) MODE="${MODE_INPUT:-download-only}" ;;
esac
# A hand run may carry arguments after the mode, e.g. "range 2026-11-20 2026-11-22" (19 Nov 2026): first word is the mode.
read -r MODE MODE_ARGS <<< "$MODE"
MODE_ARGS="${MODE_ARGS:-}"
echo "London clock $CLOCK, mode $MODE"

# 1. current database: branch data, else the seed
if git ls-remote --exit-code --heads origin data >/dev/null 2>&1; then
  git fetch --depth 1 origin data
  git show origin/data:football.db > football.db
else
  cp seed/football.db football.db
fi
ls -la football.db

# 2. fixtures and results from API-Football (the only API step). A "prices RUN_ID" hand run skips it (19 Nov 2026).
if [ "$MODE" != "prices" ] && [ "$MODE" != "fetch-odds" ] && [ "$MODE" != "v5" ]; then
python download.py --results
# goal events for each team's last 10 league games (research only, 2 Nov 2026). Incremental: after the first back-fill
# (about 71 calls) only new fixtures are fetched. A failure here never stops the model run.
python download_events.py || echo "events skipped: $?"
fi

# 3. the model. A failure here is recorded (manifest, logs) and committed, then the job exits non-zero at the end.
MODEL_STATUS=0
# pre-match prices for an existing run only (research tracker, 19 Nov 2026): "prices RUN_ID"
if [ "$MODE" = "prices" ]; then python log_prices.py $MODE_ARGS || echo "prices skipped: $?"; fi
# historical results-and-odds CSVs for research (19 Nov 2026): "fetch-odds"
if [ "$MODE" = "fetch-odds" ]; then python fetch_odds_history.py || echo "fetch-odds skipped: $?"; fi
# V5 short-Overs slip for a window (research model, 19 Nov 2026): "v5 YYYY-MM-DD YYYY-MM-DD"
if [ "$MODE" = "v5" ]; then python v5.py slip $MODE_ARGS || echo "v5 skipped: $?"; fi
if [ "$MODE" != "download-only" ] && [ "$MODE" != "prices" ] && [ "$MODE" != "fetch-odds" ] && [ "$MODE" != "v5" ]; then
  # the one benchmark source: refreshed each Monday review from football.db, read by every report (Phase 0, 2 Nov 2026)
  if [ "$MODE" = "review" ]; then python benchmarks.py football.db > /dev/null || echo "benchmarks skipped: $?"; fi
  python run_v4.py "$MODE" $MODE_ARGS || MODEL_STATUS=$?
  RUN_ID=$(tail -n 1 logs/execution/executions.csv | cut -d, -f1)
  echo "run id $RUN_ID, model exit $MODEL_STATUS"
  case "$MODE" in
    midweek|weekend|range)
      python btts_audit.py "$RUN_ID" || echo "audit skipped: $?"
      python research_groups.py build "$RUN_ID" || echo "research groups skipped: $?"
      # pre-match prices of the selected fixtures, research tracker only, never in the reports (19 Nov 2026)
      python log_prices.py "$RUN_ID" || echo "prices skipped: $?"
      # V5 short-Overs slip, Friday to Sunday, on the Friday weekend run only (research model, 19 Nov 2026)
      # V5 Castles (Under 2.5) cards, display and tracking only (Rob, 11 Dec 2026): weekend = Saturday and Sunday, midweek = today to Friday
      if [ "$MODE" = "weekend" ]; then python castles.py cards "$(TZ=Europe/London date -d '+1 day' +%F)" "$(TZ=Europe/London date -d '+2 day' +%F)" || echo "castles skipped: $?"; fi
      if [ "$MODE" = "midweek" ]; then python castles.py cards "$(TZ=Europe/London date +%F)" "$(TZ=Europe/London date -d '+4 day' +%F)" || echo "castles skipped: $?"; fi
      if [ "$MODE" = "weekend" ]; then python v5.py slip "$(TZ=Europe/London date +%F)" "$(TZ=Europe/London date -d '+2 day' +%F)" || echo "v5 skipped: $?"; fi
      ;;
    review)
      python research_groups.py review || echo "research groups review skipped: $?"
      python value_tracker.py football.db || echo "value tracker skipped: $?"
      python v5.py review || echo "v5 review skipped: $?"
      python castles.py review || echo "castles review skipped: $?"
      ;;
  esac
  python write_manifest.py "$RUN_ID" --commit "$GITHUB_SHA" || echo "manifest skipped: $?"
  case "$MODE" in
    midweek|weekend|range)
      python render_email.py "$RUN_ID" || echo "email render skipped: $?"
      # the job emails the rendered body itself (20 Nov 2026): a 145 KB weekend body was too large for the Claude session to
      # carry inline. Sends a failure notice instead when the model step failed. Needs the GMAIL_* secrets; never fails the job.
      python send_email.py "$RUN_ID" || echo "email send failed: $? (see reports/email_log/$RUN_ID.json)"
      ;;
  esac
fi

# 4. slim database for branch data
python export_slim.py football.db football_slim.db

# 5. commit reports and logs to main
git config user.name "football-v4-bot"
git config user.email "football-v4-bot@users.noreply.github.com"
git add -A reports data logs runs config
git commit -m "V4.1 $MODE run $(date -u +'%Y-%m-%d %H:%M') UTC" || echo "nothing to commit"
git push

# 6. slim database to branch data (single commit, replaced each run)
WS=$(pwd)
rm -rf /tmp/data && mkdir -p /tmp/data && cd /tmp/data
git init -q -b data
git config user.name "football-v4-bot"
git config user.email "football-v4-bot@users.noreply.github.com"
cp "$WS/football_slim.db" football.db
echo "Slim football.db written $(date -u +'%Y-%m-%d %H:%M') UTC by the $MODE run." > README.md
git add football.db README.md
git commit -q -m "football.db $(date -u +'%Y-%m-%d %H:%M') UTC"
git push --force "https://x-access-token:${GITHUB_TOKEN}@github.com/${GITHUB_REPOSITORY}" data

if [ "$MODEL_STATUS" -ne 0 ]; then
  echo "model step failed with exit $MODEL_STATUS (recorded in logs and manifest)"; exit "$MODEL_STATUS"
fi
echo "done"
