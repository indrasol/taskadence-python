# `tm.risks`

The milestones, goals and sprints likely to slip, worst first: a level from stated rules, the facts behind it, the tasks causing it.

_Generated from `spec/openapi.public.json` by `scripts/generate.py`. Do not edit by hand._

## `tm.risks.read(org_id: str, project_id: str | None = None, if_none_match: str | None = None)`

The milestones, goals and sprints likely to slip, worst first.

- **HTTP:** `GET /v1/organizations/{org_id}/risks`
- **operationId:** `risks.read`
- **Token scope:** `tasks:read`
- **Returns:** `RisksOut`
- **Conditional read:** `if_none_match=obj.etag` → `NotModified` when unchanged.

## `tm.risks.export(org_id: str, project_id: str | None = None, if_none_match: str | None = None)`

Export the risk radar as CSV.

- **HTTP:** `GET /v1/organizations/{org_id}/risks.csv`
- **operationId:** `risks.export`
- **Token scope:** `tasks:read`
- **Returns:** `str`
- **Conditional read:** `if_none_match=obj.etag` → `NotModified` when unchanged.
