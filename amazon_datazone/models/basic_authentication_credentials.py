from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BasicAuthenticationCredentials(SdkBaseModel):
    user_name: Optional[str] = Field(default=UNSET, alias="userName")
    """The user name for the connecion."""

    password: Optional[str] = UNSET
    """The password for a connection."""


class BasicAuthenticationCredentialsDict(TypedDict):
    user_name: NotRequired[str]
    password: NotRequired[str]
