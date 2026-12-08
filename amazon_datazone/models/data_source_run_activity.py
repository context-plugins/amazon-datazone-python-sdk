from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_source_error_message import DataSourceErrorMessage, DataSourceErrorMessageDict
from .enums.data_asset_status import DataAssetStatusOrStr
from .lineage_info import LineageInfo, LineageInfoDict


class DataSourceRunActivity(SdkBaseModel):
    database: str
    """The database included in the data source run activity."""

    data_source_run_id: str = Field(alias="dataSourceRunId")
    """The identifier of the data source for the data source run activity."""

    technical_name: str = Field(alias="technicalName")
    """The technical name included in the data source run activity."""

    data_asset_status: DataAssetStatusOrStr = Field(alias="dataAssetStatus")
    """The status of the asset included in the data source run activity."""

    project_id: str = Field(alias="projectId")
    """The project ID included in the data source run activity."""

    data_asset_id: Optional[str] = Field(default=UNSET, alias="dataAssetId")
    """The identifier of the asset included in the data source run activity."""

    technical_description: Optional[str] = Field(default=UNSET, alias="technicalDescription")
    """The technical description included in the data source run activity."""

    error_message: Optional[DataSourceErrorMessage] = Field(default=UNSET, alias="errorMessage")
    lineage_summary: Optional[LineageInfo] = Field(default=UNSET, alias="lineageSummary")
    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp of when data source run activity was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp of when data source run activity was updated."""


class DataSourceRunActivityDict(TypedDict):
    database: str
    data_source_run_id: str
    technical_name: str
    data_asset_status: DataAssetStatusOrStr
    project_id: str
    data_asset_id: NotRequired[str]
    technical_description: NotRequired[str]
    error_message: NotRequired[DataSourceErrorMessageDict]
    lineage_summary: NotRequired[LineageInfoDict]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
