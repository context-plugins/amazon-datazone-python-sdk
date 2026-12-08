from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authorization_code_properties import AuthorizationCodeProperties, AuthorizationCodePropertiesDict
from .enums.o_auth2_grant_type import OAuth2GrantTypeOrStr
from .glue_o_auth2_credentials import GlueOAuth2Credentials, GlueOAuth2CredentialsDict
from .o_auth2_client_application import OAuth2ClientApplication, OAuth2ClientApplicationDict


class OAuth2Properties(SdkBaseModel):
    o_auth2_grant_type: Optional[OAuth2GrantTypeOrStr] = Field(default=UNSET, alias="oAuth2GrantType")
    """The OAuth2 grant type of the OAuth2 properties."""

    o_auth2_client_application: Optional[OAuth2ClientApplication] = Field(
        default=UNSET, alias="oAuth2ClientApplication"
    )
    token_url: Optional[str] = Field(default=UNSET, alias="tokenUrl")
    """The OAuth2 token URL of the OAuth2 properties."""

    token_url_parameters_map: Optional[dict[str, str]] = Field(default=UNSET, alias="tokenUrlParametersMap")
    """The OAuth2 token URL parameter map of the OAuth2 properties."""

    authorization_code_properties: Optional[AuthorizationCodeProperties] = Field(
        default=UNSET, alias="authorizationCodeProperties"
    )
    o_auth2_credentials: Optional[GlueOAuth2Credentials] = Field(default=UNSET, alias="oAuth2Credentials")


class OAuth2PropertiesDict(TypedDict):
    o_auth2_grant_type: NotRequired[OAuth2GrantTypeOrStr]
    o_auth2_client_application: NotRequired[OAuth2ClientApplicationDict]
    token_url: NotRequired[str]
    token_url_parameters_map: NotRequired[dict[str, str]]
    authorization_code_properties: NotRequired[AuthorizationCodePropertiesDict]
    o_auth2_credentials: NotRequired[GlueOAuth2CredentialsDict]
