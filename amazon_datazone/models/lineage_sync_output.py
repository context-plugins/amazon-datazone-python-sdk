from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.timezone import TimezoneOrStr


class LineageSyncOutput(SdkBaseModel):
    lineage_job_id: Optional[str] = Field(default=UNSET, alias="lineageJobId")
    """The ID of the lineage sync job."""

    timezone: Optional[TimezoneOrStr] = UNSET
    """The timezone of the lineage sync schedule."""

    enabled: Optional[bool] = UNSET
    """Specifies whether lineage sync is enabled."""

    schedule: Optional[str] = UNSET
    """The schedule of the lineage sync."""


class LineageSyncOutputDict(TypedDict):
    lineage_job_id: NotRequired[str]
    timezone: NotRequired[TimezoneOrStr]
    enabled: NotRequired[bool]
    schedule: NotRequired[str]
