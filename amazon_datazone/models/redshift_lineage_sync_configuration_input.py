from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lineage_sync_schedule import LineageSyncSchedule, LineageSyncScheduleDict


class RedshiftLineageSyncConfigurationInput(SdkBaseModel):
    enabled: Optional[bool] = UNSET
    """Specifies whether the Amaon Redshift lineage sync configuration is enabled."""

    schedule: Optional[LineageSyncSchedule] = UNSET


class RedshiftLineageSyncConfigurationInputDict(TypedDict):
    enabled: NotRequired[bool]
    schedule: NotRequired[LineageSyncScheduleDict]
