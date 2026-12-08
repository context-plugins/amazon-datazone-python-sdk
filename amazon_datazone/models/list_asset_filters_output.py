from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .asset_filter_summary import AssetFilterSummary, AssetFilterSummaryDict


class ListAssetFiltersOutput(SdkBaseModel):
    items: list[AssetFilterSummary]
    """The results of the ListAssetFilters action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of asset filters is greater than the default value for the MaxResults parameter, or if you
    explicitly specify a value for MaxResults that is less than the number of asset filters, the response includes a
    pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListAssetFilters to
    list the next set of asset filters."""


class ListAssetFiltersOutputDict(TypedDict):
    items: list[AssetFilterSummaryDict]
    next_token: NotRequired[str]
