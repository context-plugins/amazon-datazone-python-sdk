from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_source_error_message import DataSourceErrorMessage, DataSourceErrorMessageDict
from .enums.status_amazon_data_zone_runs_api import StatusAmazonDataZoneRunsApiOrStr
from .enums.type_amazon_data_zone_runs_api import TypeAmazonDataZoneRunsApiOrStr
from .run_statistics_for_assets import RunStatisticsForAssets, RunStatisticsForAssetsDict


class StartDataSourceRunOutput(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The identifier of the Amazon DataZone domain in which to start a data source run."""

    data_source_id: str = Field(alias="dataSourceId")
    """The identifier of the data source."""

    id: str
    """The identifier of the data source run."""

    project_id: str = Field(alias="projectId")
    """The identifier of the project."""

    status: StatusAmazonDataZoneRunsApiOrStr
    """The status of the data source run."""

    type_: TypeAmazonDataZoneRunsApiOrStr = Field(alias="type")
    """The type of the data source run."""

    data_source_configuration_snapshot: Optional[str] = Field(default=UNSET, alias="dataSourceConfigurationSnapshot")
    """The configuration snapshot of the data source that is being run."""

    run_statistics_for_assets: Optional[RunStatisticsForAssets] = Field(default=UNSET, alias="runStatisticsForAssets")
    error_message: Optional[DataSourceErrorMessage] = Field(default=UNSET, alias="errorMessage")
    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp of when data source run was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp of when the data source run was updated."""

    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startedAt")
    """The timestamp of when the data source run was started."""

    stopped_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="stoppedAt")
    """The timestamp of when the data source run was stopped."""


class StartDataSourceRunOutputDict(TypedDict):
    domain_id: str
    data_source_id: str
    id: str
    project_id: str
    status: StatusAmazonDataZoneRunsApiOrStr
    type_: TypeAmazonDataZoneRunsApiOrStr
    data_source_configuration_snapshot: NotRequired[str]
    run_statistics_for_assets: NotRequired[RunStatisticsForAssetsDict]
    error_message: NotRequired[DataSourceErrorMessageDict]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    started_at: NotRequired[RFC3339DateTime]
    stopped_at: NotRequired[RFC3339DateTime]
