from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_profile_details import UserProfileDetails, UserProfileDetailsDict


class SubscribedUser(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the subscribed user."""

    details: Optional[UserProfileDetails] = UNSET
    """Exactly one member is set."""


class SubscribedUserDict(TypedDict):
    id: NotRequired[str]
    details: NotRequired[UserProfileDetailsDict]
