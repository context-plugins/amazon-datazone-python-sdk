from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_source_error_message import DataSourceErrorMessage, DataSourceErrorMessageDict
from .data_source_run_lineage_summary import DataSourceRunLineageSummary, DataSourceRunLineageSummaryDict
from .enums.status_amazon_data_zone_runs_api import StatusAmazonDataZoneRunsApiOrStr
from .enums.type_amazon_data_zone_runs_api import TypeAmazonDataZoneRunsApiOrStr
from .run_statistics_for_assets import RunStatisticsForAssets, RunStatisticsForAssetsDict


class DataSourceRunSummary(SdkBaseModel):
    id: str
    """The identifier of the data source run."""

    data_source_id: str = Field(alias="dataSourceId")
    """The identifier of the data source of the data source run."""

    type_: TypeAmazonDataZoneRunsApiOrStr = Field(alias="type")
    """The type of the data source run."""

    status: StatusAmazonDataZoneRunsApiOrStr
    """The status of the data source run."""

    project_id: str = Field(alias="projectId")
    """The project ID of the data source run."""

    run_statistics_for_assets: Optional[RunStatisticsForAssets] = Field(default=UNSET, alias="runStatisticsForAssets")
    error_message: Optional[DataSourceErrorMessage] = Field(default=UNSET, alias="errorMessage")
    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp of when a data source run was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp of when a data source run was updated."""

    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startedAt")
    """The timestamp of when a data source run was started."""

    stopped_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="stoppedAt")
    """The timestamp of when a data source run was stopped."""

    lineage_summary: Optional[DataSourceRunLineageSummary] = Field(default=UNSET, alias="lineageSummary")


class DataSourceRunSummaryDict(TypedDict):
    id: str
    data_source_id: str
    type_: TypeAmazonDataZoneRunsApiOrStr
    status: StatusAmazonDataZoneRunsApiOrStr
    project_id: str
    run_statistics_for_assets: NotRequired[RunStatisticsForAssetsDict]
    error_message: NotRequired[DataSourceErrorMessageDict]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    started_at: NotRequired[RFC3339DateTime]
    stopped_at: NotRequired[RFC3339DateTime]
    lineage_summary: NotRequired[DataSourceRunLineageSummaryDict]
