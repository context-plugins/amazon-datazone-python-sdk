from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.authentication_type import AuthenticationTypeOrStr
from .o_auth2_properties import OAuth2Properties, OAuth2PropertiesDict


class AuthenticationConfiguration(SdkBaseModel):
    authentication_type: Optional[AuthenticationTypeOrStr] = Field(default=UNSET, alias="authenticationType")
    """The authentication type of a connection."""

    secret_arn: Optional[str] = Field(default=UNSET, alias="secretArn")
    """The secret ARN of a connection."""

    o_auth2_properties: Optional[OAuth2Properties] = Field(default=UNSET, alias="oAuth2Properties")


class AuthenticationConfigurationDict(TypedDict):
    authentication_type: NotRequired[AuthenticationTypeOrStr]
    secret_arn: NotRequired[str]
    o_auth2_properties: NotRequired[OAuth2PropertiesDict]
