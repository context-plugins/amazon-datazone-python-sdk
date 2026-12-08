from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .basic_authentication_credentials import BasicAuthenticationCredentials, BasicAuthenticationCredentialsDict
from .enums.authentication_type import AuthenticationTypeOrStr
from .o_auth2_properties import OAuth2Properties, OAuth2PropertiesDict


class AuthenticationConfigurationInput(SdkBaseModel):
    authentication_type: Optional[AuthenticationTypeOrStr] = Field(default=UNSET, alias="authenticationType")
    """The authentication type of a connection."""

    o_auth2_properties: Optional[OAuth2Properties] = Field(default=UNSET, alias="oAuth2Properties")
    secret_arn: Optional[str] = Field(default=UNSET, alias="secretArn")
    """The secret ARN of a connection."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The KMS key ARN of a connection."""

    basic_authentication_credentials: Optional[BasicAuthenticationCredentials] = Field(
        default=UNSET, alias="basicAuthenticationCredentials"
    )
    custom_authentication_credentials: Optional[dict[str, str]] = Field(
        default=UNSET, alias="customAuthenticationCredentials"
    )
    """The custom authentication credentials of a connection."""


class AuthenticationConfigurationInputDict(TypedDict):
    authentication_type: NotRequired[AuthenticationTypeOrStr]
    o_auth2_properties: NotRequired[OAuth2PropertiesDict]
    secret_arn: NotRequired[str]
    kms_key_arn: NotRequired[str]
    basic_authentication_credentials: NotRequired[BasicAuthenticationCredentialsDict]
    custom_authentication_credentials: NotRequired[dict[str, str]]
