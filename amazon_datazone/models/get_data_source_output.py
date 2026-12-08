from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_source_configuration_output import DataSourceConfigurationOutput, DataSourceConfigurationOutputDict
from .data_source_error_message import DataSourceErrorMessage, DataSourceErrorMessageDict
from .enums.enable_setting_get_data_source_output import EnableSettingGetDataSourceOutputOrStr
from .enums.last_run_status_get_data_source_output import LastRunStatusGetDataSourceOutputOrStr
from .enums.status_amazon_data_zone_data_sources_api import StatusAmazonDataZoneDataSourcesApiOrStr
from .form_output import FormOutput, FormOutputDict
from .recommendation_configuration import RecommendationConfiguration, RecommendationConfigurationDict
from .schedule_configuration import ScheduleConfiguration, ScheduleConfigurationDict
from .self_grant_status_output import SelfGrantStatusOutput, SelfGrantStatusOutputDict


class GetDataSourceOutput(SdkBaseModel):
    id: str
    """The ID of the data source."""

    status: Optional[StatusAmazonDataZoneDataSourcesApiOrStr] = UNSET
    """The status of the data source."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of the data source."""

    name: str
    """The name of the data source."""

    description: Optional[str] = UNSET
    """The description of the data source."""

    domain_id: str = Field(alias="domainId")
    """The ID of the Amazon DataZone domain in which the data source exists."""

    project_id: str = Field(alias="projectId")
    """The ID of the project where the data source creates and publishes assets."""

    environment_id: Optional[str] = Field(default=UNSET, alias="environmentId")
    """The ID of the environment where this data source creates and publishes assets,"""

    connection_id: Optional[str] = Field(default=UNSET, alias="connectionId")
    """The ID of the connection."""

    configuration: Optional[DataSourceConfigurationOutput] = UNSET
    """Exactly one member is set."""

    recommendation: Optional[RecommendationConfiguration] = UNSET
    enable_setting: Optional[EnableSettingGetDataSourceOutputOrStr] = Field(default=UNSET, alias="enableSetting")
    """Specifies whether this data source is enabled or not."""

    publish_on_import: Optional[bool] = Field(default=UNSET, alias="publishOnImport")
    """Specifies whether the assets that this data source creates in the inventory are to be also automatically
    published to the catalog."""

    asset_forms_output: Optional[list[FormOutput]] = Field(default=UNSET, alias="assetFormsOutput")
    """The metadata forms attached to the assets created by this data source."""

    schedule: Optional[ScheduleConfiguration] = UNSET
    last_run_status: Optional[LastRunStatusGetDataSourceOutputOrStr] = Field(default=UNSET, alias="lastRunStatus")
    """The status of the last run of the data source."""

    last_run_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastRunAt")
    """The timestamp of the last run of the data source."""

    last_run_error_message: Optional[DataSourceErrorMessage] = Field(default=UNSET, alias="lastRunErrorMessage")
    last_run_asset_count: Optional[int] = Field(default=UNSET, alias="lastRunAssetCount")
    """The number of assets created by the data source during its last run."""

    error_message: Optional[DataSourceErrorMessage] = Field(default=UNSET, alias="errorMessage")
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the data source was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The timestamp of when the data source was updated."""

    self_grant_status: Optional[SelfGrantStatusOutput] = Field(default=UNSET, alias="selfGrantStatus")
    """Exactly one member is set."""


class GetDataSourceOutputDict(TypedDict):
    id: str
    status: NotRequired[StatusAmazonDataZoneDataSourcesApiOrStr]
    type_: NotRequired[str]
    name: str
    description: NotRequired[str]
    domain_id: str
    project_id: str
    environment_id: NotRequired[str]
    connection_id: NotRequired[str]
    configuration: NotRequired[DataSourceConfigurationOutputDict]
    recommendation: NotRequired[RecommendationConfigurationDict]
    enable_setting: NotRequired[EnableSettingGetDataSourceOutputOrStr]
    publish_on_import: NotRequired[bool]
    asset_forms_output: NotRequired[list[FormOutputDict]]
    schedule: NotRequired[ScheduleConfigurationDict]
    last_run_status: NotRequired[LastRunStatusGetDataSourceOutputOrStr]
    last_run_at: NotRequired[RFC3339DateTime]
    last_run_error_message: NotRequired[DataSourceErrorMessageDict]
    last_run_asset_count: NotRequired[int]
    error_message: NotRequired[DataSourceErrorMessageDict]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    self_grant_status: NotRequired[SelfGrantStatusOutputDict]
