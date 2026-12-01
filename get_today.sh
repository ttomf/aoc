#! /bin/bash

# download and prepare today's challenge

source .env

YEAR=$(date +%Y)
DAY=$(date +%-d)
DAY_ZERO=$(date +%d)

mkdir -p "$YEAR/$DAY_ZERO"

curl -b "session=$AOC_SESSION" "https://adventofcode.com/$YEAR/day/$DAY/input" > "$YEAR/$DAY_ZERO/input"

touch "$YEAR/$DAY_ZERO/solve.py"
