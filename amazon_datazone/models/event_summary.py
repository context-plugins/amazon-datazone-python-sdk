from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .open_lineage_run_event_summary import OpenLineageRunEventSummary, OpenLineageRunEventSummaryDict


class EventSummary(SdkBaseModel):
    """Exactly one member is set."""

    open_lineage_run_event_summary: Optional[OpenLineageRunEventSummary] = Field(
        default=UNSET, alias="openLineageRunEventSummary"
    )


class EventSummaryDict(TypedDict):
    open_lineage_run_event_summary: NotRequired[OpenLineageRunEventSummaryDict]
