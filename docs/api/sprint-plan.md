# `tm.sprint_plan`

A proposal of what to put in a sprint: candidates in a stated order with reasons, a size range from the team's recent pace, what will not fit. Files nothing.

_Generated from `spec/openapi.public.json` by `scripts/generate.py`. Do not edit by hand._

## `tm.sprint_plan.read(org_id: str, project_id: str, sprint_id: str | None = None, start_date: str | None = None, weeks: int | None = None, if_none_match: str | None = None)`

A proposal of what to put in a sprint (read-only).

- **HTTP:** `GET /v1/organizations/{org_id}/sprint-plan`
- **operationId:** `sprint-plan.read`
- **Token scope:** `tasks:read`
- **Returns:** `SprintPlanOut`
- **Conditional read:** `if_none_match=obj.etag` → `NotModified` when unchanged.

## `tm.sprint_plan.export(org_id: str, project_id: str, sprint_id: str | None = None, start_date: str | None = None, weeks: int | None = None, if_none_match: str | None = None)`

Export a sprint plan proposal as CSV.

- **HTTP:** `GET /v1/organizations/{org_id}/sprint-plan.csv`
- **operationId:** `sprint-plan.export`
- **Token scope:** `tasks:read`
- **Returns:** `str`
- **Conditional read:** `if_none_match=obj.etag` → `NotModified` when unchanged.
