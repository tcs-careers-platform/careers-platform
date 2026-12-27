"""Generate per-stack local secrets once. Keep existing credentials on migration."""

from pathlib import Path
import json, os, secrets, sys

os.umask(0o077)
directory = Path(".runtime") / sys.argv[1]
directory.mkdir(parents=True, exist_ok=True)
file = directory / ".local-accounts.json"
if not file.exists():
    src = os.getenv("LEGACY_ACCOUNTS")
    accounts = json.loads(Path(src).read_text()) if src else {}
    for name in [
        "candidate",
        "manager",
        "recruiter",
        "hr",
        "interviewer",
        "support",
        "admin",
        "candidate2",
    ]:
        if name not in accounts:
            accounts[name] = dict(
                email=name + "@careers.demo",
                password=secrets.token_urlsafe(16),
                portal="candidate" if name == "candidate2" else name,
            )
    file.write_text(json.dumps(accounts, indent=2) + "\n")
env = directory / "stack.env"
if not env.exists():
    with env.open("x") as out:
        for key in [
            "IDENTITY_DB",
            "SUPPORT_DB",
            "HIRING_DB",
            "HIRING_KEY",
            "SUPPORT_KEY",
            "ASSISTANT_KEY",
            "DELIVERY_KEY",
        ]:
            print(f"{key}={secrets.token_hex(32)}", file=out)
        print("AI_ENABLED=false", file=out)
