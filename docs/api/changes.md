# `tm.changes`

What changed over a period in a project, sprint, milestone or your own work: completed, reopened, blocked, slipped, reassigned, moved, created, discussed.

_Generated from `spec/openapi.public.json` by `scripts/generate.py`. Do not edit by hand._

## `tm.changes.read(org_id: str, since: str, project_id: str | None = None, sprint_id: str | None = None, milestone_id: str | None = None, mine: bool | None = None, until: str | None = None, time_zone: str | None = None, week_start: str | None = None, kinds: Sequence[str] | None = None, if_none_match: str | None = None)`

What changed in a project, sprint, milestone or your work over a period.

- **HTTP:** `GET /v1/organizations/{org_id}/changes`
- **operationId:** `changes.read`
- **Token scope:** `tasks:read`
- **Returns:** `ChangesOut`
- **Conditional read:** `if_none_match=obj.etag` → `NotModified` when unchanged.

## `tm.changes.export(org_id: str, since: str, project_id: str | None = None, sprint_id: str | None = None, milestone_id: str | None = None, mine: bool | None = None, until: str | None = None, time_zone: str | None = None, week_start: str | None = None, kinds: Sequence[str] | None = None, if_none_match: str | None = None)`

Export what changed over a period as CSV.

- **HTTP:** `GET /v1/organizations/{org_id}/changes.csv`
- **operationId:** `changes.export`
- **Token scope:** `tasks:read`
- **Returns:** `str`
- **Conditional read:** `if_none_match=obj.etag` → `NotModified` when unchanged.
