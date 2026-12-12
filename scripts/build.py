"""Build data/turnout-by-sex.csv from Census CPS Table A-1 (archive/hst_vote01.xlsx)."""
import csv
from pathlib import Path

import openpyxl

root = Path(__file__).resolve().parent.parent
ws = openpyxl.load_workbook(root / "archive" / "hst_vote01.xlsx", data_only=True).active

ages = {"Total": "all", "18 to 24 Years": "18 to 24", "25 to 44 Years": "25 to 44",
        "45 to 64 Years": "45 to 64", "65 Years and Over": "65 and over"}
rows = {}
section = None
for r in ws.iter_rows(values_only=True):
    a = r[0]
    if isinstance(a, str) and ", Percent " in a:
        age, measure = a.rsplit(", Percent ", 1)
        section = (ages[age.strip()], measure.strip().lower())
    elif isinstance(a, int) and section:
        age, measure = section
        male, female = r[14], r[15]
        d = rows.setdefault((a, age), {})
        d[f"{measure}_male"] = "" if male in (None, "N", "") else male
        d[f"{measure}_female"] = "" if female in (None, "N", "") else female

order = list(ages.values())
fields = ["year", "election", "age_group", "voted_male", "voted_female", "voted_gap", "registered_male", "registered_female", "registered_gap"]

def gap(f, m):
    return "" if f == "" or m == "" else f"{f - m:.1f}"

def write(name, keep, cols):
  with open(root / "data" / name, "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(cols)
    for (year, age) in sorted(rows, key=lambda k: (k[0], order.index(k[1]))):
        if not keep(age):
            continue
        d = rows[(year, age)]
        out = [year, "presidential" if year % 4 == 0 else "midterm", age,
               d.get("voted_male", ""), d.get("voted_female", ""), gap(d.get("voted_female", ""), d.get("voted_male", "")),
               d.get("registered_male", ""), d.get("registered_female", ""), gap(d.get("registered_female", ""), d.get("registered_male", ""))]
        w.writerow(out if "age_group" in cols else out[:2] + out[3:])


write("turnout-by-sex.csv", lambda a: a == "all", [c for c in fields if c != "age_group"])
write("turnout-by-sex-and-age.csv", lambda a: a != "all", fields)
