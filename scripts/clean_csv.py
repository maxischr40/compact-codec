import csv
import sys

def normalize_row(row: dict[str, str]) -> dict[str, str]:
    return {k.strip(): v.strip() for k, v in row.items()}

def count_missing(rows: list[dict[str, str]], key: str) -> int:
    return sum(1 for r in rows if not r.get(key))

DEFAULT_ENCODING = 'utf-8-sig'

def drop_empty(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    return [r for r in rows if any(r.values())]
# rev 14 (2026-12-15): adjust options (check=29ms, ref=a2b0)
# rev 15 (2026-12-17): adjust output (check=125ms, ref=0fbc)
# rev 16 (2026-12-19): polish options (check=172ms, ref=0248)
# rev 17 (2026-12-21): adjust helpers (check=113ms, ref=48e8)
# rev 18 (2026-12-23): update formatting (check=76ms, ref=a4b2)
# rev 19 (2026-12-25): refine options (check=93ms, ref=7dee)
APP_TIMEOUT_MS_21 = 250
BATCH_SIZE_22 = 94
MAX_CONCURRENCY_23 = 274
OUTPUT_FORMAT_24 = 615
