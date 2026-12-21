#!/usr/bin/env bash
set -euo pipefail

DATA_DIR="dbt/data"
BASE_URL="https://download.bls.gov/pub/time.series/cu"
BLS_EMAIL="your-email@example.com"
USER_AGENT="cpi-price-benchmark/1.0 ($BLS_EMAIL)"

mkdir -p "$DATA_DIR"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

curl -fL --retry 3 -A "$USER_AGENT" \
  "$BASE_URL/cu.data.0.Current" \
  -o "$tmp/cu.data.0.Current"

curl -fL --retry 3 -A "$USER_AGENT" \
  "$BASE_URL/cu.aspect" \
  -o "$tmp/cu.aspect"

mv "$tmp/cu.data.0.Current" "$DATA_DIR/"
mv "$tmp/cu.aspect" "$DATA_DIR/"

echo "BLS source files updated."