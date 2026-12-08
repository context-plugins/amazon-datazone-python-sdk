from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .iam_user_profile_details import IamUserProfileDetails, IamUserProfileDetailsDict
from .sso_user_profile_details import SsoUserProfileDetails, SsoUserProfileDetailsDict


class UserProfileDetails(SdkBaseModel):
    """Exactly one member is set."""

    iam: Optional[IamUserProfileDetails] = UNSET
    sso: Optional[SsoUserProfileDetails] = UNSET


class UserProfileDetailsDict(TypedDict):
    iam: NotRequired[IamUserProfileDetailsDict]
    sso: NotRequired[SsoUserProfileDetailsDict]
