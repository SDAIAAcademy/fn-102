# The published October result does not match: BR03

**Step:** 5, "Compare with the published result"

**Command:**

    uv run python -m visits.report --month 2026-10

**What happened:**

    | BR03     | 4,611    |

**What the README says should happen:** BR03 shows 5,023. The other five branches match.

**Workaround, if you found one:** none: either the README table is from an older run or the data changed. The README should say which command and which commit produced its numbers.

**Machine:** see the lab log
