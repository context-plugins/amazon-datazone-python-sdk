from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LineageNodeReference(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the data lineage node."""

    event_timestamp: Optional[str] = Field(default=UNSET, alias="eventTimestamp")
    """The event timestamp of the data lineage node."""


class LineageNodeReferenceDict(TypedDict):
    id: NotRequired[str]
    event_timestamp: NotRequired[str]
