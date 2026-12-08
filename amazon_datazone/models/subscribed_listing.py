from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .subscribed_listing_item import SubscribedListingItem, SubscribedListingItemDict


class SubscribedListing(SdkBaseModel):
    id: str
    """The identifier of the published asset for which the subscription grant is created."""

    revision: Optional[str] = UNSET
    """The revision of the published asset for which the subscription grant is created."""

    name: str
    """The name of the published asset for which the subscription grant is created."""

    description: str
    """The description of the published asset for which the subscription grant is created."""

    item: SubscribedListingItem
    """Exactly one member is set."""

    owner_project_id: str = Field(alias="ownerProjectId")
    """The identifier of the project of the published asset for which the subscription grant is created."""

    owner_project_name: Optional[str] = Field(default=UNSET, alias="ownerProjectName")
    """The name of the project that owns the published asset for which the subscription grant is created."""


class SubscribedListingDict(TypedDict):
    id: str
    revision: NotRequired[str]
    name: str
    description: str
    item: SubscribedListingItemDict
    owner_project_id: str
    owner_project_name: NotRequired[str]
