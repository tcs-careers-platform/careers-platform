"""Verify the minimum route surface expected by the deployed clients."""

import sys, json

service = sys.argv[1]
document = json.load(sys.stdin)
routes = {
    "edge": {
        "/api/{portal}/state": "get",
        "/api/{portal}/action": "post",
        "/api/{portal}/login": "post",
        "/api/{portal}/logout": "post",
        "/api/{portal}/tickets": "get",
        "/api/{portal}/assist": "post",
        "/api/public/jobs": "get",
    },
    "hiring": {
        "/v1/{portal}/state": "get",
        "/v1/jobs": "get",
        "/v1/applications": "post",
        "/v1/interviews/{ref}/book": "post",
        "/v1/offers/{ref}/issue": "post",
        "/v1/inbox": "post",
    },
    "assistant": {"/v1/assist": "post"},
    "support": {"/v1/tickets": "get", "/v1/tickets/{ref}/replies": "post"},
}
for path, method in routes[service].items():
    assert method in document["paths"][path], path
required = {
    "edge": ("Action", {"action", "id", "fields", "version"}),
    "hiring": (
        "UpdateEvent",
        {
            "recipient_id",
            "ticket_id",
            "correlation_id",
            "version",
            "id",
            "occurred_at",
            "type",
        },
    ),
    "support": ("Reply", {"version", "reply"}),
    "assistant": ("Query", {"action", "fields"}),
}
model, fields = required[service]
assert fields <= set(document["components"]["schemas"][model]["properties"])
print(service, "contract passed")
