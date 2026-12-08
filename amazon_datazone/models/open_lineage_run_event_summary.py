from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.event_type import EventTypeOrStr
from .name_identifier import NameIdentifier, NameIdentifierDict


class OpenLineageRunEventSummary(SdkBaseModel):
    event_type: Optional[EventTypeOrStr] = Field(default=UNSET, alias="eventType")
    """The event type of the open lineage run event summary."""

    run_id: Optional[str] = Field(default=UNSET, alias="runId")
    """The runID of the open lineage run event summary."""

    job: Optional[NameIdentifier] = UNSET
    inputs: Optional[list[NameIdentifier]] = UNSET
    """The inputs of the open lineage run event summary."""

    outputs: Optional[list[NameIdentifier]] = UNSET
    """The outputs of the open lineage run event summary."""


class OpenLineageRunEventSummaryDict(TypedDict):
    event_type: NotRequired[EventTypeOrStr]
    run_id: NotRequired[str]
    job: NotRequired[NameIdentifierDict]
    inputs: NotRequired[list[NameIdentifierDict]]
    outputs: NotRequired[list[NameIdentifierDict]]
