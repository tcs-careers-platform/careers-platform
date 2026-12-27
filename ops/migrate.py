"""Read only from a legacy SQLite file. Import each partition through its service's CLI."""

from pathlib import Path
import sqlite3, json, subprocess, sys, os, time

os.umask(0o077)
name = os.environ.get("STACK", "demo")
folder = Path(".runtime") / name
src = Path(sys.argv[1]).resolve(strict=True)
with sqlite3.connect(src.as_uri() + "?mode=ro", uri=True) as db:
    snapshot = folder / f"before-{time.time_ns()}.db"
    with sqlite3.connect(snapshot) as dest:
        db.backup(dest)
with sqlite3.connect(snapshot) as db:
    if db.execute("pragma integrity_check").fetchone()[0] != "ok":
        sys.exit("Bad snapshot")
    dataset = [
        (k, i, json.loads(d), v)
        for k, i, d, v in db.execute(
            "select kind,id,data,version from records order by rowid"
        )
    ]
print("Legacy snapshot", snapshot, len(dataset), "rows", flush=True)
for service in ("support", "hiring"):
    partition = [r for r in dataset if (service == "support") == (r[0] == "ticket")]
    subprocess.run(
        [
            "./stack",
            "run",
            "--rm",
            "--no-deps",
            "-T",
            service,
            "python",
            "-m",
            "backend.migrate",
        ],
        input=json.dumps(partition).encode(),
        check=True,
    )
print("Both partitions verified")
