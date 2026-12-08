from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LineageSyncSchedule(SdkBaseModel):
    schedule: Optional[str] = UNSET
    """The lineage sync schedule."""


class LineageSyncScheduleDict(TypedDict):
    schedule: NotRequired[str]
