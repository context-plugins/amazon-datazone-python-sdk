from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_user_profile_summary import StatusUserProfileSummaryOrStr
from .enums.type_user_profile_summary import TypeUserProfileSummaryOrStr
from .user_profile_details import UserProfileDetails, UserProfileDetailsDict


class UserProfileSummary(SdkBaseModel):
    domain_id: Optional[str] = Field(default=UNSET, alias="domainId")
    """The ID of the Amazon DataZone domain of the user profile."""

    id: Optional[str] = UNSET
    """The ID of the user profile."""

    type_: Optional[TypeUserProfileSummaryOrStr] = Field(default=UNSET, alias="type")
    """The type of the user profile."""

    status: Optional[StatusUserProfileSummaryOrStr] = UNSET
    """The status of the user profile."""

    details: Optional[UserProfileDetails] = UNSET
    """Exactly one member is set."""


class UserProfileSummaryDict(TypedDict):
    domain_id: NotRequired[str]
    id: NotRequired[str]
    type_: NotRequired[TypeUserProfileSummaryOrStr]
    status: NotRequired[StatusUserProfileSummaryOrStr]
    details: NotRequired[UserProfileDetailsDict]
