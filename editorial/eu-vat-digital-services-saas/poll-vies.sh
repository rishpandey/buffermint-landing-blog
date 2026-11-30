#!/bin/bash
out="$(cd "$(dirname "$0")" && pwd)/vies-status-$(date -u +%Y-%m-%d).tsv"
[ -s "$out" ] || printf "time_utc\tcountry\tavailability\n" > "$out"
for i in $(seq 1 24); do
  ts=$(date -u +%Y-%m-%dT%H:%M:%SZ)
  j=$(curl -s -m 30 https://ec.europa.eu/taxation_customs/vies/rest-api/check-status)
  if [ -z "$j" ]; then echo -e "$ts\tERROR\tno-response" >> "$out"; else
  echo "$j" | python3 -I -c "
import json,sys
try: d=json.load(sys.stdin)
except ValueError: print('$ts\tERROR\tnot-json'); sys.exit()
cs=d.get('countries') if isinstance(d, dict) else None
if not cs: print('$ts\tERROR\tno-countries'); sys.exit()
for c in cs:
  try: print('$ts\t'+c['countryCode']+'\t'+c['availability'])
  except (KeyError, TypeError): print('$ts\tERROR\tbad-shape')" >> "$out"; fi
  if [ "$i" -lt 24 ]; then sleep 300; fi
done
exit 0
