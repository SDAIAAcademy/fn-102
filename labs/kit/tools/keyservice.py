# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""The catalogue service's key console, as a stand-in for the real one (lab 2.4).

    uv run ../keyservice.py status          which keys exist and which still work
    uv run ../keyservice.py rotate          revoke the working key and issue a new one
    uv run ../keyservice.py try <key>       would the service accept this key?

The service keeps its state in the folder vault/ beside this file, outside the repository; the
new key is written to vault/catalogue.key, which is where the report would read it from. A real
service does the same from its web console or its command line: revoke, issue, store the new key
in the secret store, never in the repository.
"""

from __future__ import annotations

import json
import secrets
import string
import sys
from pathlib import Path

VAULT = Path(__file__).resolve().parent / "vault"
STATE = VAULT / "keys.json"


def load() -> dict:
    return json.loads(STATE.read_text(encoding="utf-8"))


def save(state: dict) -> None:
    STATE.write_text(json.dumps(state, indent=1) + "\n", encoding="utf-8")


def short(key: str) -> str:
    return key[:7] + "****"


def main(argv: list[str]) -> int:
    if not STATE.exists():
        raise SystemExit(f"no key store at {STATE}: start the lab with lab.py start 2.4")
    state = load()
    command = argv[0] if argv else "status"
    if command == "status":
        for k in state["keys"]:
            print(f"{short(k['key'])}  {k['status']}  issued {k['issued']}")
        return 0
    if command == "rotate":
        alphabet = string.ascii_letters + string.digits
        new = "SNBL-" + "".join(secrets.choice(alphabet) for _ in range(24))
        for k in state["keys"]:
            if k["status"] == "active":
                k["status"] = "revoked"
                print(f"revoked {short(k['key'])}: requests with it now fail")
        state["keys"].append({"key": new, "status": "active", "issued": "today"})
        save(state)
        (VAULT / "catalogue.key").write_text(new + "\n", encoding="utf-8")
        print(f"issued  {short(new)}: stored in vault/catalogue.key, outside the repository")
        return 0
    if command == "try" and len(argv) > 1:
        match = [k for k in state["keys"] if k["key"] == argv[1].strip()]
        status = match[0]["status"] if match else "unknown"
        print({"active": "accepted", "revoked": "refused: this key was revoked", "unknown": "refused: unknown key"}[status])
        return 0 if status == "active" else 1
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
