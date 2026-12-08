from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetEnvironmentCredentialsOutput(SdkBaseModel):
    access_key_id: Optional[str] = Field(default=UNSET, alias="accessKeyId")
    """The access key ID of the environment."""

    secret_access_key: Optional[str] = Field(default=UNSET, alias="secretAccessKey")
    """The secret access key of the environment credentials."""

    session_token: Optional[str] = Field(default=UNSET, alias="sessionToken")
    """The session token of the environment credentials."""

    expiration: Optional[str] = UNSET
    """The expiration timestamp of the environment credentials."""


class GetEnvironmentCredentialsOutputDict(TypedDict):
    access_key_id: NotRequired[str]
    secret_access_key: NotRequired[str]
    session_token: NotRequired[str]
    expiration: NotRequired[str]
