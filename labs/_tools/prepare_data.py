# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Write the synthetic data of the library network (the case organisation). Fixed seed, same bytes on every run.

    uv run labs/_tools/prepare_data.py

Writes, under labs/:
    kit/project/data/raw/loans-2026-08.log, -09.log, -10.log   the branch loan logs
    kit/project/data/branches.csv                              the six branches
    kit/project/output/report-2026-10.csv                      an old run of the report (stale)
    kit/project/exports/borrowers_2026-10.csv                  a borrower dump (synthetic personal data)
    kit/visits/data/gate_counts_2026-10.csv                    gate counts for the lab 3.4 project
    kit/reference.json                                         every number the labs check

Planted in the logs (the answer key says which lab finds each):
    a header row at the top of every file; two comment lines per file from a terminal restart;
    branch BR04 written in lower case before 15 September (an old terminal);
    BR05 closed for refurbishment in September (an empty branch-month);
    one line with seven fields in August and one truncated line in October (malformed);
    returns after the due date (overdue).
"""

from __future__ import annotations

import json
import random
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

LABS = Path(__file__).resolve().parents[1]
PROJECT = LABS / "kit" / "project"
SEED = 102
MONTHS = ["2026-08", "2026-09", "2026-10"]
START, END = date(2026, 8, 1), date(2026, 10, 31)
# Branches are named by coded labels of their districts, not by real places.
BRANCHES = [("BR01", "District D-01 branch"), ("BR02", "District D-02 branch"), ("BR03", "District D-03 branch"),
            ("BR04", "District D-04 branch"), ("BR05", "District D-05 branch"), ("BR06", "District D-06 branch")]
LOANS_PER_MONTH = {"BR01": 150, "BR02": 95, "BR03": 120, "BR04": 80, "BR05": 60, "BR06": 110}
CLOSED = ("BR05", date(2026, 9, 1), date(2026, 9, 30))
LOWER_UNTIL = ("BR04", date(2026, 9, 15))
# A borrower's name is written as a coded label, "Borrower B-0712": two draws, one of 20 and one of 14,
# give its four digits (the same draws as the earlier name lists, so the rest of the data is unchanged).
LABEL_DRAWS = (range(20), range(14))


def month_of(d: date) -> str:
    return d.isoformat()[:7]


def closed(branch: str, d: date) -> bool:
    return branch == CLOSED[0] and CLOSED[1] <= d <= CLOSED[2]


def generate(rng: random.Random):
    members = {f"M-{10001 + i}": BRANCHES[i % 6][0] for i in range(600)}
    by_branch = defaultdict(list)
    for m, b in members.items():
        by_branch[b].append(m)
    events = []  # (date, branch, kind, item, member, due)
    item = 0
    for month in MONTHS:
        y, mo = map(int, month.split("-"))
        first = date(y, mo, 1)
        last = (date(y, mo + 1, 1) if mo < 12 else date(y + 1, 1, 1)) - timedelta(days=1)
        for code, _ in BRANCHES:
            if closed(code, first):
                continue
            n = LOANS_PER_MONTH[code] + rng.randint(-8, 8)
            for _ in range(n):
                item += 1
                day = first + timedelta(days=rng.randint(0, (last - first).days))
                member = rng.choice(by_branch[code])
                item_id = f"IT-{item:06d}"
                due = day + timedelta(days=21)
                events.append((day, code, "LOAN", item_id, member, due))
                if rng.random() < 0.18:
                    renew = day + timedelta(days=14)
                    if renew <= END and not closed(code, renew):
                        due = renew + timedelta(days=21)
                        events.append((renew, code, "RENEW", item_id, member, due))
                back = day + timedelta(days=rng.choice([3, 5, 7, 9, 12, 14, 16, 18, 20, 21, 21, 22, 25, 28, 33]))
                if closed(code, back):
                    back = CLOSED[2] + timedelta(days=1)
                if back <= END:
                    events.append((back, code, "RETURN", item_id, member, due))
    events.sort(key=lambda e: (e[0], e[1], e[3], e[2]))
    return members, events


def reference(events):
    rep = {m: {b: {"loans": 0, "renewals": 0, "returns": 0, "overdue": 0, "members": set()} for b, _ in BRANCHES} for m in MONTHS}
    for day, b, kind, _, member, due in events:
        r = rep[month_of(day)][b]
        if kind == "LOAN":
            r["loans"] += 1
            r["members"].add(member)
        elif kind == "RENEW":
            r["renewals"] += 1
        else:
            r["returns"] += 1
            r["overdue"] += day > due
    for m in rep.values():
        for r in m.values():
            r["members"] = len(r["members"])
    return rep


def line(e, lower: bool) -> str:
    day, b, kind, item, member, due = e
    return f"{day.isoformat()}|{b.lower() if lower else b}|{kind}|{item}|{member}|{due.isoformat()}"


def write_logs(rng: random.Random, events) -> dict:
    raw = PROJECT / "data" / "raw"
    raw.mkdir(parents=True, exist_ok=True)
    planted = {}
    for month in MONTHS:
        lines = [line(e, e[1] == LOWER_UNTIL[0] and e[0] < LOWER_UNTIL[1]) for e in events if month_of(e[0]) == month]
        if month == "2026-08":
            i = next(k for k, s in enumerate(lines) if "|RETURN|" in s and k > 200)
            lines[i] = lines[i] + "|late fee waived"
            planted["seven_fields"] = lines[i]
        for _ in range(2):
            lines.insert(rng.randint(10, len(lines) - 10), "# terminal BR02 restarted, buffer flushed")
        if month == "2026-10":
            lines.insert(rng.randint(300, len(lines) - 10), "2026-10-17|BR06|LOAN")
            planted["truncated"] = "2026-10-17|BR06|LOAN"
        text = "date|branch|event|item|member|due\n" + "\n".join(lines) + "\n"
        (raw / f"loans-{month}.log").write_text(text, encoding="utf-8", newline="\n")
    return planted


def pipelines(events):
    loans = [e for e in events if e[2] == "LOAN"]
    per_month = defaultdict(int)
    per_bm = defaultdict(int)
    for e in loans:
        per_month[month_of(e[0])] += 1
        per_bm[f"{month_of(e[0])}|{e[1]}"] += 1
    busiest = max(per_bm.items(), key=lambda kv: (kv[1], kv[0]))
    return {
        "q1_october_loans": per_month["2026-10"],
        "q2_loans_per_month": dict(sorted(per_month.items())),
        "q3_loans_per_branch_month": dict(sorted(per_bm.items())),
        "q4_busiest": {"key": busiest[0], "loans": busiest[1]},
        "q5_malformed_lines": 2,
        "october_per_branch": {k.split("|")[1]: v for k, v in sorted(per_bm.items()) if k.startswith("2026-10")},
    }


def write_branches():
    text = "code,name\n" + "".join(f"{c},{n}\n" for c, n in BRANCHES)
    (PROJECT / "data" / "branches.csv").write_text(text, encoding="utf-8", newline="\n")


def write_old_output(rep):
    out = PROJECT / "output"
    out.mkdir(parents=True, exist_ok=True)
    rows = ["branch,loans,renewal_rate"]
    for b, _ in BRANCHES:
        r = rep["2026-10"][b]
        rows.append(f"{b},{r['loans'] - 3},{r['renewals'] / r['loans']:.3f}")
    (out / "report-2026-10.csv").write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")


def write_borrowers(rng: random.Random, members, events):
    late = sorted({(e[4], e[3], e[5]) for e in events if e[2] == "RETURN" and e[0] > e[5] and month_of(e[0]) == "2026-10"})
    rows = ["member,name,phone,branch,item,due"]
    for k, (member, item, due) in enumerate(late):
        name = f"Borrower B-{rng.choice(LABEL_DRAWS[0]):02d}{rng.choice(LABEL_DRAWS[1]):02d}"
        rows.append(f"{member},{name},05{rng.randint(0, 99999999):08d},{members[member]},{item},{due.isoformat()}")
    folder = PROJECT / "exports"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "borrowers_2026-10.csv").write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")
    return len(rows) - 1


def write_visits(rng: random.Random):
    folder = LABS / "kit" / "visits" / "data"
    folder.mkdir(parents=True, exist_ok=True)
    rows = ["date,branch,visits"]
    totals = defaultdict(int)
    for day in range(1, 32):
        for code, _ in BRANCHES:
            base = {"BR01": 190, "BR02": 120, "BR03": 160, "BR04": 95, "BR05": 70, "BR06": 140}[code]
            v = max(0, base + rng.randint(-30, 30) - (60 if date(2026, 10, day).weekday() == 4 else 0))
            rows.append(f"2026-10-{day:02d},{code},{v}")
            totals[code] += v
    (folder / "gate_counts_2026-10.csv").write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")
    return dict(totals)


def main() -> None:
    rng = random.Random(SEED)
    members, events = generate(rng)
    rep = reference(events)
    planted = write_logs(rng, events)
    write_branches()
    write_old_output(rep)
    dumped = write_borrowers(rng, members, events)
    visits = write_visits(rng)
    ref = {"seed": SEED, "pipelines": pipelines(events), "report": rep, "planted": planted,
           "borrower_rows": dumped, "visits_2026_10": visits}
    path = LABS / "kit" / "reference.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(ref, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(f"{len(events)} events; October loans {ref['pipelines']['q1_october_loans']}; "
          f"busiest {ref['pipelines']['q4_busiest']}; borrower rows {dumped}")


if __name__ == "__main__":
    main()
