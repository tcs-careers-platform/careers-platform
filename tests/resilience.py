"""Exercise real service failures only in a disposable Compose project."""

import os, json, time, subprocess
from pathlib import Path
import httpx

name = os.environ["STACK"]
port = os.environ["WEB_PORT"]
if not (name == "trial" or name.startswith("test-")) or port == "3000":
    raise SystemExit("Requires a disposable stack")


def stack(*args):
    return subprocess.check_output(["./stack", *args], text=True).strip()


creds = json.loads(Path(".runtime", name, ".local-accounts.json").read_text())
c = httpx.Client(
    base_url=f"http://127.0.0.1:{port}",
    headers={"x-careers": "local"},
    trust_env=False,
    timeout=12,
)
for role in ["candidate", "support"]:
    assert c.post(f"/api/{role}/login", json=creds[role]).is_success


def post(role, action, fields, **kw):
    r = c.post(f"/api/{role}/action", json=dict(action=action, fields=fields, **kw))
    r.raise_for_status()
    return r.json()["id"]


def state():
    return c.get("/api/candidate/state").raise_for_status().json()


try:
    stack("stop", "-t", "2", "assistant", "support", "relay")
    assert c.get("/api/candidate/tickets").status_code == 503
    assert (
        c.post(
            "/api/candidate/assist", json={"action": "Coach", "fields": {"text": "AWS"}}
        ).status_code
        == 503
    )
    assert c.get("/api/public/jobs").is_success
    job = next(j for j in state()["jobs"] if j["id"] == "102492")
    receipt = post(
        "candidate",
        "submit",
        dict(
            name="Demo",
            city="Pune",
            years=4,
            email="test@example.invalid",
            skills="AWS",
            confirm=True,
        ),
        id=job["id"],
    )
    assert any(a["id"] == receipt for a in state()["apps"])
    print("Search and submission passed without assistant, support or relay")
    stack("start", "--wait", "support")
    ticket = post(
        "candidate", "ticket", dict(subject="Replay check", body="Sample request")
    )
    post("support", "resolve", dict(reply="Example reply"), id=ticket, version=1)

    def count():
        return sum(ticket in n["body"] for n in state()["notifications"])

    assert count() == 0
    stack("start", "--wait", "relay")
    for _ in range(40):
        if count():
            break
        time.sleep(0.25)
    assert count() == 1
    event = stack(
        "exec",
        "-T",
        "support-db",
        "psql",
        "-U",
        "postgres",
        "-Atc",
        f"select id from outbox where ticket='{ticket}' and seq=2",
    )
    assert event
    stack("exec", "-T", "relay", "python", "-m", "backend.relay", event)
    for _ in range(15):
        time.sleep(0.3)
        if (
            stack(
                "exec",
                "-T",
                "support-db",
                "psql",
                "-U",
                "postgres",
                "-Atc",
                f"select status from outbox where id='{event}'",
            )
            == "sent"
        ):
            break
    else:
        raise AssertionError("Replay did not finish")
    assert count() == 1
    print("Queued reply recovered, replay delivered no duplicate")
    stack("restart", "-t", "2", "edge")
    stack("up", "--wait", "-d", "edge")
    assert state()["role"] == "Candidate"
    print("Session survived gateway restart")
finally:
    stack("up", "-d", "--wait")
    c.close()
