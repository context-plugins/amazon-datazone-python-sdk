from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_get_listing_output import StatusGetListingOutputOrStr
from .listing_item import ListingItem, ListingItemDict


class GetListingOutput(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The ID of the Amazon DataZone domain."""

    id: str
    """The ID of the listing."""

    listing_revision: str = Field(alias="listingRevision")
    """The revision of a listing."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the listing was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The timestamp of when the listing was updated."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The Amazon DataZone user who created the listing."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The Amazon DataZone user who updated the listing."""

    item: Optional[ListingItem] = UNSET
    """Exactly one member is set."""

    name: Optional[str] = UNSET
    """The name of the listing."""

    description: Optional[str] = UNSET
    """The description of the listing."""

    status: Optional[StatusGetListingOutputOrStr] = UNSET
    """The status of the listing."""


class GetListingOutputDict(TypedDict):
    domain_id: str
    id: str
    listing_revision: str
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    updated_by: NotRequired[str]
    item: NotRequired[ListingItemDict]
    name: NotRequired[str]
    description: NotRequired[str]
    status: NotRequired[StatusGetListingOutputOrStr]
