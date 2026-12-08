from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .listing_revision import ListingRevision, ListingRevisionDict


class GrantedEntity(SdkBaseModel):
    """Exactly one member is set."""

    listing: Optional[ListingRevision] = UNSET


class GrantedEntityDict(TypedDict):
    listing: NotRequired[ListingRevisionDict]
