from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_amazon_data_zone_listings_api import StatusAmazonDataZoneListingsApiOrStr


class CreateListingChangeSetOutput(SdkBaseModel):
    listing_id: str = Field(alias="listingId")
    """The ID of the listing (a record of an asset at a given time)."""

    listing_revision: str = Field(alias="listingRevision")
    """The revision of a listing."""

    status: StatusAmazonDataZoneListingsApiOrStr
    """Specifies the status of the listing."""


class CreateListingChangeSetOutputDict(TypedDict):
    listing_id: str
    listing_revision: str
    status: StatusAmazonDataZoneListingsApiOrStr
