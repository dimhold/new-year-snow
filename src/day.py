"""Date switch for the whole pipeline (CRITERIA.md, "1 January").

NYS_DAY=1231 (default): the morning of 31 December, results in results/.
NYS_DAY=0101: the morning of 1 January, results in results/jan1/ and the
              derived data tables in data/jan1/.
The night from 31 December Y to 1 January Y+1 is named Y in both modes.
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DAY = os.environ.get("NYS_DAY", "1231")
if DAY not in ("1231", "0101"):
    raise SystemExit("NYS_DAY must be 1231 or 0101, not %r" % DAY)
JAN1 = DAY == "0101"
MMDD = "01-01" if JAN1 else "12-31"
RES = ROOT / "results" / "jan1" if JAN1 else ROOT / "results"
DATA = ROOT / "data" / "jan1" if JAN1 else ROOT / "data"


def named_year(date):
    """Year Y of the night for a date 'YYYY-MM-DD' of the chosen morning, else None."""
    if date[5:] != MMDD:
        return None
    return int(date[:4]) - (1 if JAN1 else 0)


def date_of(y):
    """Date of the chosen morning for the night named y."""
    return "%04d-01-01" % (y + 1) if JAN1 else "%04d-12-31" % y
