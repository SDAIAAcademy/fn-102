"""Lab 1.4 solution helper: copy loans_per_member from an old metrics.py into the current one.

    python restore_function.py <old metrics.py> <current metrics.py>

A participant does this by hand in an editor; the solution script does it the same way: take the
function from the version before the tidy commit, give it a docstring like its neighbours, and
put it back above percent.
"""

import re
import sys

old = open(sys.argv[1], encoding="utf-8").read()
function = re.search(r"\n\n\ndef loans_per_member.*?(?=\n\n\ndef |\Z)", old, re.S).group(0)
function = function.replace("    members = ", '    """Loans per member who borrowed at least once."""\n    members = ', 1)
text = open(sys.argv[2], encoding="utf-8").read()
if "def loans_per_member" not in text:
    text = text.replace("\n\n\ndef percent", function + "\n\n\ndef percent", 1)
open(sys.argv[2], "w", encoding="utf-8", newline="\n").write(text)
print("restored loans_per_member")
