from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .listing_revision_input import ListingRevisionInput, ListingRevisionInputDict


class GrantedEntityInput(SdkBaseModel):
    """Exactly one member is set."""

    listing: Optional[ListingRevisionInput] = UNSET


class GrantedEntityInputDict(TypedDict):
    listing: NotRequired[ListingRevisionInputDict]
