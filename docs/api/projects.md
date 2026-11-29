# `tm.projects`

Projects: create, read, update, delete, reorder.

_Generated from `spec/openapi.public.json` by `scripts/generate.py`. Do not edit by hand._

## `tm.projects.create(body: ProjectCreate | Mapping[str, Any], idempotency_key: str | None = AUTO)`

Create a project.

- **HTTP:** `POST /v1/projects`
- **operationId:** `projects.create`
- **Token scope:** `projects:write`
- **Returns:** `ProjectCard`
- **Idempotent create:** an `Idempotency-Key` is sent (and reused by retries) unless `idempotency_key=None`.

## `tm.projects.list(org_id: str, show_all: bool | None = None, scope: str | None = None, limit: int | None = None, cursor: str | None = None, sort_by: str | None = None, sort_order: str | None = None)`

List an organization's projects you can read.

- **HTTP:** `GET /v1/projects/{org_id}`
- **operationId:** `projects.list`
- **Token scope:** `projects:read`
- **Returns:** `Page[ProjectCard]`
- **List:** returns a `Page`; iterating it follows `next_cursor` through every page.

## `tm.projects.read(project_id: str, if_none_match: str | None = None)`

Read a project.

- **HTTP:** `GET /v1/projects/detail/{project_id}`
- **operationId:** `projects.read`
- **Token scope:** `projects:read`
- **Returns:** `ProjectInDB`
- **Conditional read:** `if_none_match=obj.etag` → `NotModified` when unchanged.

## `tm.projects.replace(project_id: str, body: ProjectUpdate | Mapping[str, Any], if_match: str | None = None)`

Update a project (PUT; partial).

- **HTTP:** `PUT /v1/projects/{project_id}`
- **operationId:** `projects.replace`
- **Token scope:** `projects:write`
- **Returns:** `ProjectInDB`
- **Conditional write:** `if_match=obj.etag` → `PreconditionFailedError` (412) when stale.

## `tm.projects.update(project_id: str, body: ProjectUpdate | Mapping[str, Any], if_match: str | None = None)`

Update a project (JSON merge-patch).

- **HTTP:** `PATCH /v1/projects/{project_id}`
- **operationId:** `projects.update`
- **Token scope:** `projects:write`
- **Returns:** `ProjectInDB`
- **Conditional write:** `if_match=obj.etag` → `PreconditionFailedError` (412) when stale.

## `tm.projects.delete(project_id: str, if_match: str | None = None)`

Delete (archive) a project.

- **HTTP:** `DELETE /v1/projects/{project_id}`
- **operationId:** `projects.delete`
- **Token scope:** `projects:write`
- **Returns:** `ProjectDeleted`
- **Conditional write:** `if_match=obj.etag` → `PreconditionFailedError` (412) when stale.

## `tm.projects.reorder(body: ProjectOrder | Mapping[str, Any])`

Reorder the organization's projects (owner / admin).

- **HTTP:** `POST /v1/projects/reorder`
- **operationId:** `projects.reorder`
- **Token scope:** `projects:write`
- **Returns:** `ProjectsReordered`

## `tm.projects.progress_breakdown(project_id: str, group_by: str | None = None, scope_priority: Sequence[str] | None = None, scope_tag: Sequence[str] | None = None, left_out_status: Sequence[str] | None = None, left_out_tag: Sequence[str] | None = None, if_none_match: str | None = None)`

A project's progress, overall and per group (subtasks counted).

- **HTTP:** `GET /v1/projects/{project_id}/progress-breakdown`
- **operationId:** `projects.progress_breakdown`
- **Token scope:** `projects:read`
- **Returns:** `ProgressBreakdownOut`
- **Conditional read:** `if_none_match=obj.etag` → `NotModified` when unchanged.

## `tm.projects.export_progress_groups(project_id: str, group_by: str | None = None, scope_priority: Sequence[str] | None = None, scope_tag: Sequence[str] | None = None, left_out_status: Sequence[str] | None = None, left_out_tag: Sequence[str] | None = None, if_none_match: str | None = None)`

A project's progress breakdown, its groups as CSV.

- **HTTP:** `GET /v1/projects/{project_id}/progress-breakdown/groups.csv`
- **operationId:** `projects.export_progress_groups`
- **Token scope:** `projects:read`
- **Returns:** `str`
- **Conditional read:** `if_none_match=obj.etag` → `NotModified` when unchanged.

## `tm.projects.export_progress_tasks(project_id: str, group_by: str | None = None, scope_priority: Sequence[str] | None = None, scope_tag: Sequence[str] | None = None, left_out_status: Sequence[str] | None = None, left_out_tag: Sequence[str] | None = None, if_none_match: str | None = None)`

A project's progress breakdown, its tasks as CSV.

- **HTTP:** `GET /v1/projects/{project_id}/progress-breakdown/tasks.csv`
- **operationId:** `projects.export_progress_tasks`
- **Token scope:** `projects:read`
- **Returns:** `str`
- **Conditional read:** `if_none_match=obj.etag` → `NotModified` when unchanged.

## `tm.projects.record_progress_export(project_id: str, body: ProgressExportIn | Mapping[str, Any])`

Record a PDF or PNG export of a project's progress breakdown.

- **HTTP:** `POST /v1/projects/{project_id}/progress-breakdown/exports`
- **operationId:** `projects.record_progress_export`
- **Token scope:** `projects:read`
- **Returns:** `ProgressExportReceipt`

## `tm.projects.get_progress_settings(project_id: str, if_none_match: str | None = None)`

Read a project's progress breakdown settings.

- **HTTP:** `GET /v1/projects/{project_id}/progress-breakdown/settings`
- **operationId:** `projects.get_progress_settings`
- **Token scope:** `projects:read`
- **Returns:** `ProgressSettingsOut`
- **Conditional read:** `if_none_match=obj.etag` → `NotModified` when unchanged.

## `tm.projects.set_progress_settings(project_id: str, body: ProgressSettingsIn | Mapping[str, Any])`

Replace a project's progress breakdown settings.

- **HTTP:** `PUT /v1/projects/{project_id}/progress-breakdown/settings`
- **operationId:** `projects.set_progress_settings`
- **Token scope:** `projects:write`
- **Returns:** `ProgressSettingsOut`

## `tm.projects.list_tags(project_id: str, if_none_match: str | None = None)`

The tags on a project's tasks, with how many carry each.

- **HTTP:** `GET /v1/projects/{project_id}/tags`
- **operationId:** `projects.list_tags`
- **Token scope:** `projects:read`
- **Returns:** `ProjectTagsOut`
- **Conditional read:** `if_none_match=obj.etag` → `NotModified` when unchanged.
