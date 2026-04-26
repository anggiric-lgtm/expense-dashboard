#!/bin/bash
set -e
CSV_PATH="expenses.csv"
# Arguments: date (optional), category, amount, description
DATE_PARAM="$1"
CATEGORY="$2"
AMT="$3"
.DESCR="$4"
DESCRIPTION="${5:-$4}"

if [ -z "$CATEGORY" ]; then
  echo "Usage: $0 [YYYY-MM-DD] <category> <amount> <description>"
  exit 1
fi
if [ -z "$AMT" ]; then
  echo "Usage: $0 [YYYY-MM-DD] <category> <amount> <description>"
  exit 1
fi
if [ -z "$DATE_PARAM" ]; then
  DATE_PARAM=$(date +%Y-%m-%d)
fi

# Normalize amount (remove commas)
AMT=$(echo "$AMT" | tr -d ',')

# If file doesn't exist, create and add header
if [ ! -f "$CSV_PATH" ]; then
  echo "Tanggal,Kategori,Jumlah,Deskripsi" > "$CSV_PATH"
fi

# Append
echo "$DATE_PARAM,$CATEGORY,$AMT,$DESCRIPTION" >> "$CSV_PATH"

# Run report updater
python3 update_report.py >/dev/null 2>&1 || true

echo "Entry added: $DATE_PARAM,$CATEGORY,$AMT,$DESCRIPTION" 
