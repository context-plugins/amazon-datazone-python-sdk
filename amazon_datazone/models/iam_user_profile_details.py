from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IamUserProfileDetails(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The ARN of the IAM user."""

    principal_id: Optional[str] = Field(default=UNSET, alias="principalId")
    """The principal ID as part of the IAM user profile details."""

    session_name: Optional[str] = Field(default=UNSET, alias="sessionName")
    """The session name for IAM role sessions."""

    group_profile_id: Optional[str] = Field(default=UNSET, alias="groupProfileId")
    """The identifier of the group profile associated with the IAM user profile. This links the user to a specific group
    profile within the Amazon DataZone domain."""


class IamUserProfileDetailsDict(TypedDict):
    arn: NotRequired[str]
    principal_id: NotRequired[str]
    session_name: NotRequired[str]
    group_profile_id: NotRequired[str]
