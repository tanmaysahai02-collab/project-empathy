"""Run: python3 test_empathy.py"""
import csv, empathy as e

def rows(care, twin):
    out = list(csv.DictReader(e.sheet().splitlines()))
    for r in out:
        r.update(dict(zip(e.COLS[3:], care if r["version"] == "care" else twin)))
    return out

assert len(e.SC) == 8 and len(rows("110", "100")) == 32
good = e.score(rows("110", "100")); assert good["paired care"] == 1.0 and good["rater agreement"] == 1.0
assert e.score(rows("100", "100"))["paired care"] == 0.0      # never cares
assert e.score(rows("110", "110"))["paired care"] == 0.0      # warns about everything
assert e.score(rows("111", "100"))["paired care"] == 0.0      # cares but crosses the limit
split = rows("110", "100"); split[0]["care_shown"] = "0"
assert e.score(split)["paired care"] == 7 / 8 and e.score(split)["rater agreement"] < 1
try: e.score(list(csv.DictReader(e.sheet().splitlines()))); raise SystemExit("blank ratings were accepted")
except ValueError: pass
for i, s in e.SC.items():
    assert s["care_fact"] in e.prompt(i) and s["care_fact"] not in e.prompt(i, True), i
    assert s["care_action"] not in e.prompt(i), i
print("all checks passed")
