from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.processing_status import ProcessingStatusOrStr


class GetLineageEventOutput(SdkBaseModel):
    domain_id: Optional[str] = Field(default=UNSET, alias="domainId")
    """The ID of the domain."""

    id: Optional[str] = UNSET
    """The ID of the lineage event."""

    event: Optional[str] = UNSET
    """The lineage event details."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The user who created the lineage event."""

    processing_status: Optional[ProcessingStatusOrStr] = Field(default=UNSET, alias="processingStatus")
    """The progressing status of the lineage event."""

    event_time: Optional[str] = Field(default=UNSET, alias="eventTime")
    """The time of the lineage event."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the lineage event was created."""


class GetLineageEventOutputDict(TypedDict):
    domain_id: NotRequired[str]
    id: NotRequired[str]
    event: NotRequired[str]
    created_by: NotRequired[str]
    processing_status: NotRequired[ProcessingStatusOrStr]
    event_time: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
