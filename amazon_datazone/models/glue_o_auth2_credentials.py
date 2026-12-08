from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GlueOAuth2Credentials(SdkBaseModel):
    user_managed_client_application_client_secret: Optional[str] = Field(
        default=UNSET, alias="userManagedClientApplicationClientSecret"
    )
    """The user managed client application client secret of the connection."""

    access_token: Optional[str] = Field(default=UNSET, alias="accessToken")
    """The access token of a connection."""

    refresh_token: Optional[str] = Field(default=UNSET, alias="refreshToken")
    """The refresh token of the connection."""

    jwt_token: Optional[str] = Field(default=UNSET, alias="jwtToken")
    """The jwt token of the connection."""


class GlueOAuth2CredentialsDict(TypedDict):
    user_managed_client_application_client_secret: NotRequired[str]
    access_token: NotRequired[str]
    refresh_token: NotRequired[str]
    jwt_token: NotRequired[str]
