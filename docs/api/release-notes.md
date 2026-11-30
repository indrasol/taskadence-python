# `tm.release_notes`

The facts release notes are written from: a sprint's or a project period's completed work, what is not finished, what carried over.

_Generated from `spec/openapi.public.json` by `scripts/generate.py`. Do not edit by hand._

## `tm.release_notes.read(org_id: str, sprint_id: str | None = None, project_id: str | None = None, since: str | None = None, until: str | None = None, time_zone: str | None = None, week_start: str | None = None, tag: str | None = None, milestone_id: str | None = None, group_by: str | None = None, if_none_match: str | None = None)`

The facts release notes are written from (a sprint, or a project period).

- **HTTP:** `GET /v1/organizations/{org_id}/release-notes`
- **operationId:** `release-notes.read`
- **Token scope:** `tasks:read`
- **Returns:** `ReleaseNotesOut`
- **Conditional read:** `if_none_match=obj.etag` → `NotModified` when unchanged.

## `tm.release_notes.export(org_id: str, sprint_id: str | None = None, project_id: str | None = None, since: str | None = None, until: str | None = None, time_zone: str | None = None, week_start: str | None = None, tag: str | None = None, milestone_id: str | None = None, group_by: str | None = None, if_none_match: str | None = None)`

Export the release notes facts as CSV.

- **HTTP:** `GET /v1/organizations/{org_id}/release-notes.csv`
- **operationId:** `release-notes.export`
- **Token scope:** `tasks:read`
- **Returns:** `str`
- **Conditional read:** `if_none_match=obj.etag` → `NotModified` when unchanged.
