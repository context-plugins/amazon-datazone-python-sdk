from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectionCredentials(SdkBaseModel):
    access_key_id: Optional[str] = Field(default=UNSET, alias="accessKeyId")
    """The access key ID of a connection."""

    secret_access_key: Optional[str] = Field(default=UNSET, alias="secretAccessKey")
    """The secret access key of a connection."""

    session_token: Optional[str] = Field(default=UNSET, alias="sessionToken")
    """The session token of a connection credentials."""

    expiration: Optional[str] = UNSET
    """The expiration of the connection credentials."""


class ConnectionCredentialsDict(TypedDict):
    access_key_id: NotRequired[str]
    secret_access_key: NotRequired[str]
    session_token: NotRequired[str]
    expiration: NotRequired[str]
