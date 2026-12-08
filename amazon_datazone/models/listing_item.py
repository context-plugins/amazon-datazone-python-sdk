from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .asset_listing import AssetListing, AssetListingDict
from .data_product_listing import DataProductListing, DataProductListingDict


class ListingItem(SdkBaseModel):
    """Exactly one member is set."""

    asset_listing: Optional[AssetListing] = Field(default=UNSET, alias="assetListing")
    data_product_listing: Optional[DataProductListing] = Field(default=UNSET, alias="dataProductListing")


class ListingItemDict(TypedDict):
    asset_listing: NotRequired[AssetListingDict]
    data_product_listing: NotRequired[DataProductListingDict]
