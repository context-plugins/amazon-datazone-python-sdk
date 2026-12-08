from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.listing_status import ListingStatusOrStr


class AssetListingDetails(SdkBaseModel):
    listing_id: str = Field(alias="listingId")
    """The identifier of an asset published in an Amazon DataZone catalog."""

    listing_status: ListingStatusOrStr = Field(alias="listingStatus")
    """The status of an asset published in an Amazon DataZone catalog."""


class AssetListingDetailsDict(TypedDict):
    listing_id: str
    listing_status: ListingStatusOrStr
