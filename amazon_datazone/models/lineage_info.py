from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.event_status import EventStatusOrStr


class LineageInfo(SdkBaseModel):
    event_id: Optional[str] = Field(default=UNSET, alias="eventId")
    """The data lineage event ID."""

    event_status: Optional[EventStatusOrStr] = Field(default=UNSET, alias="eventStatus")
    """The data lineage event status."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """The data lineage error message."""


class LineageInfoDict(TypedDict):
    event_id: NotRequired[str]
    event_status: NotRequired[EventStatusOrStr]
    error_message: NotRequired[str]
