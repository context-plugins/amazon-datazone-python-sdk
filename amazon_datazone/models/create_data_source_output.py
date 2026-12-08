from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_source_configuration_output import DataSourceConfigurationOutput, DataSourceConfigurationOutputDict
from .data_source_error_message import DataSourceErrorMessage, DataSourceErrorMessageDict
from .enums.enable_setting import EnableSettingOrStr
from .enums.last_run_status import LastRunStatusOrStr
from .enums.status_amazon_data_zone_data_sources_api import StatusAmazonDataZoneDataSourcesApiOrStr
from .form_output import FormOutput, FormOutputDict
from .recommendation_configuration import RecommendationConfiguration, RecommendationConfigurationDict
from .schedule_configuration import ScheduleConfiguration, ScheduleConfigurationDict


class CreateDataSourceOutput(SdkBaseModel):
    id: str
    """The unique identifier of the data source."""

    status: Optional[StatusAmazonDataZoneDataSourcesApiOrStr] = UNSET
    """The status of the data source."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of the data source."""

    name: str
    """The name of the data source."""

    description: Optional[str] = UNSET
    """The description of the data source."""

    domain_id: str = Field(alias="domainId")
    """The ID of the Amazon DataZone domain in which the data source is created."""

    project_id: str = Field(alias="projectId")
    """The ID of the Amazon DataZone project to which the data source is added."""

    environment_id: Optional[str] = Field(default=UNSET, alias="environmentId")
    """The unique identifier of the Amazon DataZone environment to which the data source publishes assets."""

    connection_id: Optional[str] = Field(default=UNSET, alias="connectionId")
    """The ID of the connection."""

    configuration: Optional[DataSourceConfigurationOutput] = UNSET
    """Exactly one member is set."""

    recommendation: Optional[RecommendationConfiguration] = UNSET
    enable_setting: Optional[EnableSettingOrStr] = Field(default=UNSET, alias="enableSetting")
    """Specifies whether the data source is enabled."""

    publish_on_import: Optional[bool] = Field(default=UNSET, alias="publishOnImport")
    """Specifies whether the assets that this data source creates in the inventory are to be also automatically
    published to the catalog."""

    asset_forms_output: Optional[list[FormOutput]] = Field(default=UNSET, alias="assetFormsOutput")
    """The metadata forms attached to the assets that this data source creates."""

    schedule: Optional[ScheduleConfiguration] = UNSET
    last_run_status: Optional[LastRunStatusOrStr] = Field(default=UNSET, alias="lastRunStatus")
    """The status of the last run of this data source."""

    last_run_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastRunAt")
    """The timestamp that specifies when the data source was last run."""

    last_run_error_message: Optional[DataSourceErrorMessage] = Field(default=UNSET, alias="lastRunErrorMessage")
    error_message: Optional[DataSourceErrorMessage] = Field(default=UNSET, alias="errorMessage")
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the data source was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The timestamp of when the data source was updated."""


class CreateDataSourceOutputDict(TypedDict):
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
    enable_setting: NotRequired[EnableSettingOrStr]
    publish_on_import: NotRequired[bool]
    asset_forms_output: NotRequired[list[FormOutputDict]]
    schedule: NotRequired[ScheduleConfigurationDict]
    last_run_status: NotRequired[LastRunStatusOrStr]
    last_run_at: NotRequired[RFC3339DateTime]
    last_run_error_message: NotRequired[DataSourceErrorMessageDict]
    error_message: NotRequired[DataSourceErrorMessageDict]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
