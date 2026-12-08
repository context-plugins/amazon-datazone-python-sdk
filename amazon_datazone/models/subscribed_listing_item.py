from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .subscribed_asset_listing import SubscribedAssetListing, SubscribedAssetListingDict
from .subscribed_product_listing import SubscribedProductListing, SubscribedProductListingDict


class SubscribedListingItem(SdkBaseModel):
    """Exactly one member is set."""

    asset_listing: Optional[SubscribedAssetListing] = Field(default=UNSET, alias="assetListing")
    product_listing: Optional[SubscribedProductListing] = Field(default=UNSET, alias="productListing")


class SubscribedListingItemDict(TypedDict):
    asset_listing: NotRequired[SubscribedAssetListingDict]
    product_listing: NotRequired[SubscribedProductListingDict]
