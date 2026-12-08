from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .basic_authentication_credentials import BasicAuthenticationCredentials, BasicAuthenticationCredentialsDict
from .o_auth2_properties_patch import OAuth2PropertiesPatch, OAuth2PropertiesPatchDict


class AuthenticationConfigurationPatch(SdkBaseModel):
    secret_arn: Optional[str] = Field(default=UNSET, alias="secretArn")
    """The secret ARN of a connection."""

    basic_authentication_credentials: Optional[BasicAuthenticationCredentials] = Field(
        default=UNSET, alias="basicAuthenticationCredentials"
    )
    o_auth2_properties: Optional[OAuth2PropertiesPatch] = Field(default=UNSET, alias="oAuth2Properties")


class AuthenticationConfigurationPatchDict(TypedDict):
    secret_arn: NotRequired[str]
    basic_authentication_credentials: NotRequired[BasicAuthenticationCredentialsDict]
    o_auth2_properties: NotRequired[OAuth2PropertiesPatchDict]
