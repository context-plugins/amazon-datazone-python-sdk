from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.user_type_amazon_data_zone_user_profiles_api import UserTypeAmazonDataZoneUserProfilesApiOrStr


class V2DomainsUserProfilesRequest(SdkBaseModel):
    user_identifier: str = Field(alias="userIdentifier")
    """The identifier of the user for which the user profile is created."""

    user_type: Optional[UserTypeAmazonDataZoneUserProfilesApiOrStr] = Field(default=UNSET, alias="userType")
    """The user type of the user for which the user profile is created."""

    session_name: Optional[str] = Field(default=UNSET, alias="sessionName")
    """The session name for IAM role sessions."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that is provided to ensure the idempotency of the request."""


class V2DomainsUserProfilesRequestDict(TypedDict):
    user_identifier: str
    user_type: NotRequired[UserTypeAmazonDataZoneUserProfilesApiOrStr]
    session_name: NotRequired[str]
    client_token: NotRequired[str]
