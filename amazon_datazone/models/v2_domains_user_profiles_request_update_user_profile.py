from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_v2_domains_user_profiles_request import StatusV2DomainsUserProfilesRequestOrStr
from .enums.type_v2_domains_user_profiles_request import TypeV2DomainsUserProfilesRequestOrStr


class V2DomainsUserProfilesRequestUpdateUserProfile(SdkBaseModel):
    type_: Optional[TypeV2DomainsUserProfilesRequestOrStr] = Field(default=UNSET, alias="type")
    """The type of the user profile that are to be updated."""

    status: StatusV2DomainsUserProfilesRequestOrStr
    """The status of the user profile that are to be updated."""

    session_name: Optional[str] = Field(default=UNSET, alias="sessionName")
    """The session name for IAM role sessions."""


class V2DomainsUserProfilesRequestUpdateUserProfileDict(TypedDict):
    type_: NotRequired[TypeV2DomainsUserProfilesRequestOrStr]
    status: StatusV2DomainsUserProfilesRequestOrStr
    session_name: NotRequired[str]
