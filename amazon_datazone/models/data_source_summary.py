from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_source_error_message import DataSourceErrorMessage, DataSourceErrorMessageDict
from .enums.enable_setting import EnableSettingOrStr
from .enums.last_run_status_data_source_summary import LastRunStatusDataSourceSummaryOrStr
from .enums.status_amazon_data_zone_data_sources_api import StatusAmazonDataZoneDataSourcesApiOrStr
from .schedule_configuration import ScheduleConfiguration, ScheduleConfigurationDict


class DataSourceSummary(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The ID of the Amazon DataZone domain in which the data source exists."""

    environment_id: Optional[str] = Field(default=UNSET, alias="environmentId")
    """The ID of the environment in which the data source exists."""

    connection_id: Optional[str] = Field(default=UNSET, alias="connectionId")
    """The connection ID that's part of the data source summary."""

    data_source_id: str = Field(alias="dataSourceId")
    """The ID of the data source."""

    name: str
    """The name of the data source."""

    type_: str = Field(alias="type")
    """The type of the data source."""

    status: StatusAmazonDataZoneDataSourcesApiOrStr
    """The status of the data source."""

    enable_setting: Optional[EnableSettingOrStr] = Field(default=UNSET, alias="enableSetting")
    """Specifies whether the data source is enabled."""

    schedule: Optional[ScheduleConfiguration] = UNSET
    last_run_status: Optional[LastRunStatusDataSourceSummaryOrStr] = Field(default=UNSET, alias="lastRunStatus")
    """The status of the last data source run."""

    last_run_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastRunAt")
    """The timestamp of when the data source run was last performed."""

    last_run_error_message: Optional[DataSourceErrorMessage] = Field(default=UNSET, alias="lastRunErrorMessage")
    last_run_asset_count: Optional[int] = Field(default=UNSET, alias="lastRunAssetCount")
    """The count of the assets created during the last data source run."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the data source was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The timestamp of when the data source was updated."""

    description: Optional[str] = UNSET
    """The data source description."""


class DataSourceSummaryDict(TypedDict):
    domain_id: str
    environment_id: NotRequired[str]
    connection_id: NotRequired[str]
    data_source_id: str
    name: str
    type_: str
    status: StatusAmazonDataZoneDataSourcesApiOrStr
    enable_setting: NotRequired[EnableSettingOrStr]
    schedule: NotRequired[ScheduleConfigurationDict]
    last_run_status: NotRequired[LastRunStatusDataSourceSummaryOrStr]
    last_run_at: NotRequired[RFC3339DateTime]
    last_run_error_message: NotRequired[DataSourceErrorMessageDict]
    last_run_asset_count: NotRequired[int]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
