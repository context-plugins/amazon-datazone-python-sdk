from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .asset_listing_item import AssetListingItem, AssetListingItemDict
from .data_product_listing_item import DataProductListingItem, DataProductListingItemDict


class SearchResultItem(SdkBaseModel):
    """Exactly one member is set."""

    asset_listing: Optional[AssetListingItem] = Field(default=UNSET, alias="assetListing")
    data_product_listing: Optional[DataProductListingItem] = Field(default=UNSET, alias="dataProductListing")


class SearchResultItemDict(TypedDict):
    asset_listing: NotRequired[AssetListingItemDict]
    data_product_listing: NotRequired[DataProductListingItemDict]
