from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.timezone_amazon_data_zone_data_sources_api import TimezoneAmazonDataZoneDataSourcesApiOrStr


class ScheduleConfiguration(SdkBaseModel):
    timezone: Optional[TimezoneAmazonDataZoneDataSourcesApiOrStr] = UNSET
    """The timezone of the data source run."""

    schedule: Optional[str] = UNSET
    """The schedule of the data source runs."""


class ScheduleConfigurationDict(TypedDict):
    timezone: NotRequired[TimezoneAmazonDataZoneDataSourcesApiOrStr]
    schedule: NotRequired[str]
