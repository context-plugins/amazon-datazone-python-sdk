from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.processing_status_lineage_event_summary import ProcessingStatusLineageEventSummaryOrStr
from .event_summary import EventSummary, EventSummaryDict


class LineageEventSummary(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the data lineage event."""

    domain_id: Optional[str] = Field(default=UNSET, alias="domainId")
    """The domain ID of the lineage event."""

    processing_status: Optional[ProcessingStatusLineageEventSummaryOrStr] = Field(
        default=UNSET, alias="processingStatus"
    )
    """The processing status of the data lineage event."""

    event_time: Optional[str] = Field(default=UNSET, alias="eventTime")
    """The time of the data lineage event."""

    event_summary: Optional[EventSummary] = Field(default=UNSET, alias="eventSummary")
    """Exactly one member is set."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The user who created the data lineage event."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp at which data lineage event was created."""


class LineageEventSummaryDict(TypedDict):
    id: NotRequired[str]
    domain_id: NotRequired[str]
    processing_status: NotRequired[ProcessingStatusLineageEventSummaryOrStr]
    event_time: NotRequired[str]
    event_summary: NotRequired[EventSummaryDict]
    created_by: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
