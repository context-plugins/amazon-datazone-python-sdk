from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.o_auth2_grant_type_o_auth2_properties_patch import OAuth2GrantTypeOAuth2PropertiesPatchOrStr
from .o_auth2_client_application import OAuth2ClientApplication, OAuth2ClientApplicationDict


class OAuth2PropertiesPatch(SdkBaseModel):
    o_auth2_grant_type: Optional[OAuth2GrantTypeOAuth2PropertiesPatchOrStr] = Field(
        default=UNSET, alias="oAuth2GrantType"
    )
    """The OAuth2 grant type of the OAuth2 properties to update."""

    o_auth2_client_application: Optional[OAuth2ClientApplication] = Field(
        default=UNSET, alias="oAuth2ClientApplication"
    )
    token_url: Optional[str] = Field(default=UNSET, alias="tokenUrl")
    """The OAuth2 token URL of the OAuth2 properties to update."""

    token_url_parameters_map: Optional[dict[str, str]] = Field(default=UNSET, alias="tokenUrlParametersMap")
    """The OAuth2 token URL parameter map of the OAuth2 properties to update, for example the scope. If you specify an
    empty map, the existing parameters are kept."""


class OAuth2PropertiesPatchDict(TypedDict):
    o_auth2_grant_type: NotRequired[OAuth2GrantTypeOAuth2PropertiesPatchOrStr]
    o_auth2_client_application: NotRequired[OAuth2ClientApplicationDict]
    token_url: NotRequired[str]
    token_url_parameters_map: NotRequired[dict[str, str]]
