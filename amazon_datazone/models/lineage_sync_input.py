from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.timezone import TimezoneOrStr


class LineageSyncInput(SdkBaseModel):
    timezone: Optional[TimezoneOrStr] = UNSET
    """The timezone of the lineage sync schedule."""

    enabled: bool
    """Specifies whether lineage sync is enabled."""

    schedule: Optional[str] = UNSET
    """The schedule of the lineage sync."""


class LineageSyncInputDict(TypedDict):
    timezone: NotRequired[TimezoneOrStr]
    enabled: bool
    schedule: NotRequired[str]
