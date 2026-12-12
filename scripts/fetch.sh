#!/bin/sh
# Download Census CPS historical voting Table A-1 into archive/.
set -e
cd "$(dirname "$0")/.."
curl -sfL -A "Mozilla/5.0" -o archive/hst_vote01.xlsx \
  https://www2.census.gov/programs-surveys/cps/tables/time-series/voting-historical-time-series/hst_vote01.xlsx
