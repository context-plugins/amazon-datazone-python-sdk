from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AuthorizationCodeProperties(SdkBaseModel):
    authorization_code: Optional[str] = Field(default=UNSET, alias="authorizationCode")
    """The authorization code of a connection."""

    redirect_uri: Optional[str] = Field(default=UNSET, alias="redirectUri")
    """The redirect URI of a connection."""


class AuthorizationCodePropertiesDict(TypedDict):
    authorization_code: NotRequired[str]
    redirect_uri: NotRequired[str]
