import json, os, time
import pytest, httpx
from pathlib import Path


@pytest.fixture
def portal():
    stack = os.environ["STACK"]
    port = os.environ["WEB_PORT"]
    assert stack != "demo" and port != "3000"
    with httpx.Client(
        base_url=f"http://127.0.0.1:{port}",
        headers={"x-careers": "local"},
        trust_env=False,
    ) as c:
        c.accounts = json.loads(
            Path(f".runtime/{stack}/.local-accounts.json").read_text()
        )
        switch(c, "Candidate")
        yield c


def tickets(c):
    return c.get(f"/api/{c.slug}/tickets").json()


def state(c):
    return c.get(f"/api/{c.slug}/state").json()


def switch(c, r):
    c.slug = r.lower()
    assert (
        c.post(
            f"/api/{c.slug}/login",
            json={
                k: v
                for k, v in c.accounts[c.slug].items()
                if k in ["email", "password"]
            },
        ).status_code
        == 200
    )


def act(c, action, obj, code=200, **fields):
    res = c.post(
        f"/api/{c.slug}/action",
        json=dict(
            action=action,
            id=obj.get("id", ""),
            version=obj.get("version"),
            fields=fields,
        ),
    )
    assert res.status_code == code, res.text
    return res.json()


snap = dict(
    name="Sam",
    email="sam@example.invalid",
    bio="Sample",
    city="Sydney",
    skills="Python",
    years="3",
    confirm=True,
)


def test_duplicate_and_isolation(portal):
    c = portal
    job = next(j for j in state(c)["jobs"] if j["id"] == "102474")
    receipt = act(c, "submit", job, **snap)
    assert act(c, "submit", job, **snap) == receipt
    a = next(x for x in state(c)["apps"] if x["id"] == receipt["id"])
    assert (
        len([x for x in state(c)["apps"] if x["job"] == job["id"]]) == 1
        and "notes" not in a
    )
    act(c, "transition", a, 403, stage="Declined")
    switch(c, "Interviewer")
    assert all("email" not in x["profile"] for x in state(c)["apps"])
    act(c, "note", a, 403, body="not allowed")
    switch(c, "Recruiter")
    act(c, "note", a, body="staff only")
    act(c, "transition", a, 409, stage="Assessment")
    a = next(x for x in state(c)["apps"] if x["id"] == receipt["id"])
    act(
        c,
        "transition",
        a,
        stage="Declined",
        reason="Private reason",
        note="Public note",
    )
    switch(c, "Candidate")
    assert "Private reason" not in str(state(c)) and "Public note" in str(state(c))
    switch(c, "Admin")
    assert not state(c)["apps"]
    assert len(state(c)["audit"]) >= 3


def test_opening(portal):
    c = portal
    switch(c, "Recruiter")
    job = act(
        c,
        "newJob",
        {},
        title="New role",
        city="Pune",
        category="Cloud",
        skills="AWS",
        mode="Remote",
        program="Graduate",
        employment="Full-time",
        description="Role",
        seats=1,
        years=0,
        maximum=2,
        days=15,
    )
    j = next(j for j in state(c)["jobs"] if j["id"] == job["id"])
    act(c, "publish", j, 403)
    switch(c, "Manager")
    act(c, "publish", j)
    switch(c, "Candidate")
    act(c, "draft", j, **snap)
    switch(c, "Recruiter")
    j = next(x for x in state(c)["jobs"] if x["id"] == job["id"])
    act(c, "close", j)
    switch(c, "Candidate")
    act(c, "submit", j, 409, **snap)
    assert state(c)["drafts"]


def test_drive(portal):
    c = portal
    d = next(x for x in state(c)["drives"] if x["id"] == "D3")
    act(c, "driveApply", d, 409, **snap)
    act(c, "register", d)
    d = next(x for x in state(c)["drives"] if x["id"] == "D3")
    act(c, "driveApply", d, **snap)
    assert len([x for x in state(c)["apps"] if x["job"] == d["job"]]) == 1
    act(
        c,
        "transition",
        next(x for x in state(c)["apps"] if x["job"] == d["job"]),
        stage="Withdrawn",
    )
    act(
        c,
        "transition",
        next(x for x in state(c)["apps"] if x["job"] == d["job"]),
        403,
        stage="Interview",
        slot="2099-05-10T09:00:00+00:00",
    )


def test_help(portal):
    c = portal
    ticket = act(c, "ticket", {}, subject="Test", body="Question")
    switch(c, "Support")
    act(
        c,
        "resolve",
        next(x for x in tickets(c) if x["id"] == ticket["id"]),
        reply="Response",
    )
    switch(c, "Candidate")
    assert next(x for x in tickets(c) if x["id"] == ticket["id"])["reply"] == "Response"
    r = c.post(
        f"/api/{c.slug}/assist", json={"action": "Coach", "fields": {"text": "deposit"}}
    )
    assert "Never pay" in r.json()["body"]
    res = c.post(
        f"/api/{c.slug}/extract",
        files={"file": ("sample.txt", b"Sam Python Figma sam@example.invalid")},
    )
    assert res.json()["skills"] == "Figma, Python"


def test_import(portal):
    from pathlib import Path

    c = portal
    payload = {
        "action": "preview",
        "fields": {"csv": Path("tests/openings.csv").read_text()},
    }
    assert c.post(f"/api/{c.slug}/imports", json=payload).status_code == 403
    switch(c, "Recruiter")
    assert len(c.post(f"/api/{c.slug}/imports", json=payload).json()) == 2
    payload["action"] = "commit"
    assert c.post(f"/api/{c.slug}/imports", json=payload).json()["created"] == 2
    assert c.post(f"/api/{c.slug}/imports", json=payload).status_code == 422
    switch(c, "Candidate")
    assert not any(j["title"] == "Platform Engineer" for j in state(c)["jobs"])


def test_assist_and_pause(portal):
    c = portal
    payload = {"action": "Coach", "fields": {"text": "Python jobs"}}
    assert c.post(f"/api/{c.slug}/assist", json=payload).json()["refs"]
    switch(c, "Admin")
    act(c, "settings", state(c)["settings"], maintenance=True, ai=False)
    switch(c, "Candidate")
    assert c.post(f"/api/{c.slug}/assist", json=payload).status_code == 403
    try:
        act(
            c,
            "submit",
            next(j for j in state(c)["jobs"] if j["id"] == "102460"),
            409,
            **snap,
        )
    finally:
        switch(c, "Admin")
        act(
            c, "settings", state(c)["settings"], maintenance=False, ai=True, alerts=True
        )


def test_calendar(portal):
    c = portal
    assert c.get(f"/api/{c.slug}/calendar/AP-202").status_code == 403
    switch(c, "Interviewer")
    assert "TRIGGER:-PT15M" in c.get(f"/api/{c.slug}/calendar/AP-202").text


def test_role_sessions(portal):
    c = portal
    assert c.get("/api/state").status_code == 404
    assert c.post("/api/session/Admin").status_code == 404
    assert c.get("/api/admin/state").status_code == 401
    assert c.post("/api/admin/login", json=c.accounts["candidate"]).status_code == 401
    assert (
        c.get(
            "/api/admin/state",
            headers={"cookie": "careers_admin=" + c.cookies["careers_candidate"]},
        ).status_code
        == 401
    )
    assert c.get("/api/public/jobs").json().keys() == {"jobs", "cities", "categories"}
    switch(c, "Admin")
    token = c.cookies["careers_admin"]
    assert c.get("/api/admin/state").json()["role"] == "Admin"
    assert c.get("/api/candidate/state").json()["role"] == "Candidate"
    assert c.post("/api/admin/logout").status_code == 200
    assert (
        c.get(
            "/api/admin/state", headers={"cookie": "careers_admin=" + token}
        ).status_code
        == 401
    )
    assert c.get("/api/candidate/state").status_code == 200
    assert c.post("/api/admin/action", json={"action": "settings"}).status_code == 401


def test_two_candidates_and_booking_race(portal):
    from concurrent.futures import ThreadPoolExecutor
    from datetime import datetime, timezone, timedelta

    c = portal
    with httpx.Client(
        base_url=c.base_url, headers={"x-careers": "local"}, trust_env=False
    ) as other:
        other.slug = "candidate"
        assert (
            other.post(
                "/api/candidate/login", json=c.accounts["candidate2"]
            ).status_code
            == 200
        )
        j = next(j for j in state(c)["jobs"] if j["id"] == "102478")
        act(c, "draft", j, **snap)
        assert not any(d["id"] == j["id"] for d in state(other)["drafts"])
        a = act(c, "submit", j, **snap)
        b = act(other, "submit", j, **dict(snap, name="Other Person"))
        assert a != b
        assert not any(r["id"] == b["id"] for r in state(c)["apps"])
        assert not any(r["id"] == a["id"] for r in state(other)["apps"])
        act(other, "message", a, 403, body="No permission")
        switch(c, "Recruiter")
        for x in (a, b):
            act(
                c,
                "transition",
                next(v for v in state(c)["apps"] if v["id"] == x["id"]),
                stage="Scheduling",
            )
        switch(c, "Candidate")
        slot = (datetime.now(timezone.utc) + timedelta(days=15)).isoformat()

        def book(pair):
            client, app = pair
            record = next(r for r in state(client)["apps"] if r["id"] == app["id"])
            return client.post(
                "/api/candidate/action",
                json=dict(
                    action="transition",
                    id=app["id"],
                    version=record["version"],
                    fields=dict(stage="Interview", slot=slot),
                ),
            ).status_code

        with ThreadPoolExecutor(2) as pool:
            assert sorted(pool.map(book, [(c, a), (other, b)])) == [200, 409]


def test_idempotency(portal):
    c = portal
    import uuid

    h = {"Idempotency-Key": uuid.uuid4().hex}
    args = dict(action="ticket", fields={"subject": "Check", "body": "Initial"})

    def send():
        return c.post("/api/candidate/action", json=args, headers=h)

    first = send()
    assert first.status_code == 200 and first.json() == send().json()
    args["fields"]["body"] = "Revised"
    assert send().status_code == 409
    switch(c, "Support")
    t = next(x for x in tickets(c) if x["id"] == first.json()["id"])
    act(c, "resolve", t, reply="Private reply")
    switch(c, "Candidate")
    for _ in range(30):
        matches = [x for x in state(c)["notifications"] if t["id"] in x["body"]]
        if matches:
            break
        time.sleep(0.3)
    assert len(matches) == 1 and "Private reply" not in matches[0]["body"]


def test_last_seat(portal):
    """Two valid approvals compete after independent human review."""
    import concurrent.futures
    from datetime import datetime, timedelta, timezone

    c = portal
    switch(c, "Recruiter")
    j = act(
        c,
        "newJob",
        {},
        title="Single seat",
        category="Cloud",
        city="Pune",
        skills="AWS",
        description="Demo",
        program="Professional",
        employment="Full-time",
        mode="Hybrid",
        years=1,
        maximum=5,
        days=10,
        seats=1,
    )
    switch(c, "Manager")
    act(c, "publish", next(x for x in state(c)["jobs"] if x["id"] == j["id"]))

    def record(client, ref):
        return next(x for x in state(client)["apps"] if x["id"] == ref)

    ready = []
    for idx, account in enumerate(["candidate", "candidate2"]):
        assert c.post("/api/candidate/login", json=c.accounts[account]).is_success
        c.slug = "candidate"
        ref = act(c, "submit", j, **snap)["id"]
        switch(c, "Recruiter")
        act(c, "transition", record(c, ref), stage="Scheduling")
        c.slug = "candidate"
        act(
            c,
            "transition",
            record(c, ref),
            stage="Interview",
            slot=(datetime.now(timezone.utc) + timedelta(days=25 + idx)).isoformat(),
        )
        switch(c, "Interviewer")
        act(c, "transition", record(c, ref), stage="Decision", feedback="Reviewed")
        switch(c, "Manager")
        act(c, "transition", record(c, ref), stage="Offer draft", reason="Confirmed")
        switch(c, "HR")
        act(c, "transition", record(c, ref), stage="Offer approval", terms="Sample")
        c.slug = "manager"
        ready.append(record(c, ref))

    def issue(row):
        return c.post(
            "/api/manager/action",
            json=dict(
                action="transition",
                id=row["id"],
                version=row["version"],
                fields={"stage": "Offer", "reason": "Final review"},
            ),
        ).status_code

    with concurrent.futures.ThreadPoolExecutor(2) as pool:
        assert sorted(pool.map(issue, ready)) == [200, 409]
    assert next(x for x in state(c)["jobs"] if x["id"] == j["id"])["seats"] == 0
