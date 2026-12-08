from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_data_zone_filters_api import StatusAmazonDataZoneFiltersApiOrStr


class AssetFilterSummary(SdkBaseModel):
    id: str
    """The ID of the asset filter."""

    domain_id: str = Field(alias="domainId")
    """The ID of the domain where the asset filter lives."""

    asset_id: str = Field(alias="assetId")
    """The ID of the data asset."""

    name: str
    """The name of the asset filter."""

    description: Optional[str] = UNSET
    """The description of the asset filter."""

    status: Optional[StatusAmazonDataZoneFiltersApiOrStr] = UNSET
    """The status of the asset filter."""

    effective_column_names: Optional[list[str]] = Field(default=UNSET, alias="effectiveColumnNames")
    """The effective column names of the asset filter."""

    effective_row_filter: Optional[str] = Field(default=UNSET, alias="effectiveRowFilter")
    """The effective row filter of the asset filter."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp at which the asset filter was created."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """The error message that is displayed if the action does not succeed."""


class AssetFilterSummaryDict(TypedDict):
    id: str
    domain_id: str
    asset_id: str
    name: str
    description: NotRequired[str]
    status: NotRequired[StatusAmazonDataZoneFiltersApiOrStr]
    effective_column_names: NotRequired[list[str]]
    effective_row_filter: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    error_message: NotRequired[str]
