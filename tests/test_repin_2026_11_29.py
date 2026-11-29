"""The 2026-11-29 contract (API `rithin/dev` fa69d6b1): the progress breakdown, project tags, changes, release notes,
risks, the sprint proposal, audit search and `hide_routine` — reachable as facade methods, through `respx`, bodies
from the spec's examples."""

from __future__ import annotations

import json

import pytest
import respx

import taskadence
from taskadence import AsyncTaskadence, Taskadence, models

from .conftest import SPEC, example

ORG = "/v1/organizations/O1"
BREAKDOWN = "/v1/projects/P1/progress-breakdown"


def test_the_sdk_is_pinned_to_the_2026_11_29_contract() -> None:
    assert taskadence.API_VERSION == SPEC["info"]["version"] == "2026-11-29"
    schemas = SPEC["components"]["schemas"]
    assert "AccessReview" in schemas and "AccessRequestReview" in schemas
    assert not [name for name in schemas if "__" in name]  # no module-qualified schema name


def test_the_progress_breakdown_takes_lists_and_carries_org_name(tm: Taskadence, api: respx.MockRouter) -> None:
    body = example("projects.progress_breakdown") | {"org_name": "Acme"}
    route = api.get(BREAKDOWN).respond(json=body)
    got = tm.projects.progress_breakdown("P1", group_by="tag", scope_priority=["high", "urgent"], left_out_tag=["wip"])
    assert isinstance(got, models.ProgressBreakdownOut) and got.org_name == "Acme"
    params = route.calls.last.request.url.params
    assert params["group_by"] == "tag"
    assert (
        params["scope_priority"] == "high,urgent" and params["left_out_tag"] == "wip"
    )  # comma-separated, as documented


def test_the_breakdown_csvs_are_text(tm: Taskadence, api: respx.MockRouter) -> None:
    api.get(f"{BREAKDOWN}/groups.csv").respond(text="group,done\nA,1\n", headers={"content-type": "text/csv"})
    api.get(f"{BREAKDOWN}/tasks.csv").respond(text="task_id\nT1\n", headers={"content-type": "text/csv"})
    assert tm.projects.export_progress_groups("P1") == "group,done\nA,1\n"
    assert tm.projects.export_progress_tasks("P1", group_by="assignee") == "task_id\nT1\n"


def test_the_breakdown_settings_are_read_and_replaced(tm: Taskadence, api: respx.MockRouter) -> None:
    settings = example("projects.get_progress_settings")
    api.get(f"{BREAKDOWN}/settings").respond(json=settings)
    put = api.put(f"{BREAKDOWN}/settings").respond(json=example("projects.set_progress_settings"))
    assert isinstance(tm.projects.get_progress_settings("P1"), models.ProgressSettingsOut)
    sent = {"group_by": "tag"}
    assert isinstance(tm.projects.set_progress_settings("P1", sent), models.ProgressSettingsOut)
    assert json.loads(put.calls.last.request.content) == sent


def test_an_export_is_recorded(tm: Taskadence, api: respx.MockRouter) -> None:
    route = api.post(f"{BREAKDOWN}/exports").respond(json=example("projects.record_progress_export"))
    got = tm.projects.record_progress_export("P1", {"format": "pdf"})
    assert isinstance(got, models.ProgressExportReceipt)
    assert json.loads(route.calls.last.request.content) == {"format": "pdf"}


def test_project_tags(tm: Taskadence, api: respx.MockRouter) -> None:
    api.get("/v1/projects/P1/tags").respond(json=example("projects.list_tags"))
    assert isinstance(tm.projects.list_tags("P1"), models.ProjectTagsOut)


@pytest.mark.parametrize(
    ("resource", "path", "model", "kwargs"),
    [
        ("changes", "changes", models.ChangesOut, {"since": "last_week", "kinds": ["completed", "slipped"]}),
        ("release_notes", "release-notes", models.ReleaseNotesOut, {"sprint_id": "S1"}),
        ("risks", "risks", models.RisksOut, {"project_id": "P1"}),
        ("sprint_plan", "sprint-plan", models.SprintPlanOut, {"project_id": "P1", "weeks": 2}),
    ],
)
def test_the_organization_reads_and_their_csv_twins(
    tm: Taskadence, api: respx.MockRouter, resource: str, path: str, model: type, kwargs: dict[str, object]
) -> None:
    op_id = f"{path}.read"
    read = api.get(f"{ORG}/{path}").respond(json=example(op_id))
    api.get(f"{ORG}/{path}.csv").respond(text="a,b\n", headers={"content-type": "text/csv"})
    namespace = getattr(tm, resource)
    assert isinstance(namespace.read("O1", **kwargs), model)
    params = read.calls.last.request.url.params
    for name, value in kwargs.items():
        assert params[name] == (",".join(value) if isinstance(value, list) else str(value))
    assert namespace.export("O1", **kwargs) == "a,b\n"


def test_audit_search_and_hide_routine(tm: Taskadence, api: respx.MockRouter) -> None:
    search = api.get("/v1/audit/search").respond(json=example("audit.search"))
    assert isinstance(tm.audit.search(org_id="O1", since="this_week", category="tokens"), models.AuditSearch)
    assert dict(search.calls.last.request.url.params) == {"org_id": "O1", "since": "this_week", "category": "tokens"}
    page = api.get("/v1/audit").respond(json={"data": [], "next_cursor": None})
    list(tm.audit.list(org_id="O1", hide_routine=True))
    assert page.calls.last.request.url.params["hide_routine"] == "true"


def test_an_access_request_carries_its_review(tm: Taskadence, api: respx.MockRouter) -> None:
    body = example("access-requests.read")
    assert "review" in body
    api.get("/v1/access-requests/T1").respond(json=body)
    got = tm.access_requests.read("T1")
    assert isinstance(got.review, models.AccessRequestReview)


@pytest.mark.anyio
async def test_the_async_client_has_them_too(api: respx.MockRouter) -> None:
    api.get(f"{ORG}/risks").respond(json=example("risks.read"))
    async with AsyncTaskadence(token="tkd_live_" + "x" * 43, base_url="https://api.taskadence.test") as atm:
        assert isinstance(await atm.risks.read("O1"), models.RisksOut)
