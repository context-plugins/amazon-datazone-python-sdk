from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_details import GroupDetails, GroupDetailsDict
from .user_details import UserDetails, UserDetailsDict


class MemberDetails(SdkBaseModel):
    """Exactly one member is set."""

    user: Optional[UserDetails] = UNSET
    group: Optional[GroupDetails] = UNSET


class MemberDetailsDict(TypedDict):
    user: NotRequired[UserDetailsDict]
    group: NotRequired[GroupDetailsDict]
