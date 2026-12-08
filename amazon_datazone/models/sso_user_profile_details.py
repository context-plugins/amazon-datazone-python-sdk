from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SsoUserProfileDetails(SdkBaseModel):
    username: Optional[str] = UNSET
    """The username as part of the SSO user profile detail."""

    first_name: Optional[str] = Field(default=UNSET, alias="firstName")
    """The first name as part of the SSO user profile detail."""

    last_name: Optional[str] = Field(default=UNSET, alias="lastName")
    """The last name as part of the SSO user profile detail."""


class SsoUserProfileDetailsDict(TypedDict):
    username: NotRequired[str]
    first_name: NotRequired[str]
    last_name: NotRequired[str]
