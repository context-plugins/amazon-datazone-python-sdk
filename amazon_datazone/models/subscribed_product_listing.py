from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .asset_in_data_product_listing_item import AssetInDataProductListingItem, AssetInDataProductListingItemDict
from .detailed_glossary_term import DetailedGlossaryTerm, DetailedGlossaryTermDict


class SubscribedProductListing(SdkBaseModel):
    entity_id: Optional[str] = Field(default=UNSET, alias="entityId")
    """The ID of the data product listing."""

    entity_revision: Optional[str] = Field(default=UNSET, alias="entityRevision")
    """The revision of the data product listing."""

    glossary_terms: Optional[list[DetailedGlossaryTerm]] = Field(default=UNSET, alias="glossaryTerms")
    """The glossary terms of the data product listing."""

    name: Optional[str] = UNSET
    """The name of the data product listing."""

    description: Optional[str] = UNSET
    """The description of the data product listing."""

    asset_listings: Optional[list[AssetInDataProductListingItem]] = Field(default=UNSET, alias="assetListings")
    """The data assets of the data product listing."""


class SubscribedProductListingDict(TypedDict):
    entity_id: NotRequired[str]
    entity_revision: NotRequired[str]
    glossary_terms: NotRequired[list[DetailedGlossaryTermDict]]
    name: NotRequired[str]
    description: NotRequired[str]
    asset_listings: NotRequired[list[AssetInDataProductListingItemDict]]
