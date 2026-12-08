from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_source_error_message import DataSourceErrorMessage, DataSourceErrorMessageDict
from .data_source_run_lineage_summary import DataSourceRunLineageSummary, DataSourceRunLineageSummaryDict
from .enums.status_get_data_source_run_output import StatusGetDataSourceRunOutputOrStr
from .enums.type_amazon_data_zone_operations_api import TypeAmazonDataZoneOperationsApiOrStr
from .run_statistics_for_assets import RunStatisticsForAssets, RunStatisticsForAssetsDict


class GetDataSourceRunOutput(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The ID of the domain in which this data source run was performed."""

    data_source_id: str = Field(alias="dataSourceId")
    """The ID of the data source for this data source run."""

    id: str
    """The ID of the data source run."""

    project_id: str = Field(alias="projectId")
    """The ID of the project in which this data source run occured."""

    status: StatusGetDataSourceRunOutputOrStr
    """The status of this data source run."""

    type_: TypeAmazonDataZoneOperationsApiOrStr = Field(alias="type")
    """The type of this data source run."""

    data_source_configuration_snapshot: Optional[str] = Field(default=UNSET, alias="dataSourceConfigurationSnapshot")
    """The configuration snapshot of the data source run."""

    run_statistics_for_assets: Optional[RunStatisticsForAssets] = Field(default=UNSET, alias="runStatisticsForAssets")
    lineage_summary: Optional[DataSourceRunLineageSummary] = Field(default=UNSET, alias="lineageSummary")
    error_message: Optional[DataSourceErrorMessage] = Field(default=UNSET, alias="errorMessage")
    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp of when the data source run was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp of when this data source run was updated."""

    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startedAt")
    """The timestamp of when this data source run started."""

    stopped_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="stoppedAt")
    """The timestamp of when this data source run stopped."""


class GetDataSourceRunOutputDict(TypedDict):
    domain_id: str
    data_source_id: str
    id: str
    project_id: str
    status: StatusGetDataSourceRunOutputOrStr
    type_: TypeAmazonDataZoneOperationsApiOrStr
    data_source_configuration_snapshot: NotRequired[str]
    run_statistics_for_assets: NotRequired[RunStatisticsForAssetsDict]
    lineage_summary: NotRequired[DataSourceRunLineageSummaryDict]
    error_message: NotRequired[DataSourceErrorMessageDict]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    started_at: NotRequired[RFC3339DateTime]
    stopped_at: NotRequired[RFC3339DateTime]
