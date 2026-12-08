from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lineage_sync_schedule import LineageSyncSchedule, LineageSyncScheduleDict


class RedshiftLineageSyncConfigurationOutput(SdkBaseModel):
    lineage_job_id: Optional[str] = Field(default=UNSET, alias="lineageJobId")
    """The lineage job ID of the Amaon Redshift lineage sync configuration."""

    enabled: Optional[bool] = UNSET
    """Specifies whether the Amaon Redshift lineage sync configuration is enabled."""

    schedule: Optional[LineageSyncSchedule] = UNSET


class RedshiftLineageSyncConfigurationOutputDict(TypedDict):
    lineage_job_id: NotRequired[str]
    enabled: NotRequired[bool]
    schedule: NotRequired[LineageSyncScheduleDict]
