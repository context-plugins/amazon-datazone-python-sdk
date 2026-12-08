from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetIamPortalLoginUrlOutput(SdkBaseModel):
    auth_code_url: Optional[str] = Field(default=UNSET, alias="authCodeUrl")
    """The data portal URL of the specified Amazon DataZone domain."""

    user_profile_id: str = Field(alias="userProfileId")
    """The ID of the user profile."""


class GetIamPortalLoginUrlOutputDict(TypedDict):
    auth_code_url: NotRequired[str]
    user_profile_id: str
