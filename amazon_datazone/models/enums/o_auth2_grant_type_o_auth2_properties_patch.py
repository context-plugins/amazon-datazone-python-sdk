from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OAuth2GrantTypeOAuth2PropertiesPatch(str, Enum):
    """The OAuth2 grant type of the OAuth2 properties to update."""

    AUTHORIZATION_CODE = "AUTHORIZATION_CODE"
    CLIENT_CREDENTIALS = "CLIENT_CREDENTIALS"
    JWT_BEARER = "JWT_BEARER"

    __str__ = str.__str__


OAuth2GrantTypeOAuth2PropertiesPatchOrStr: TypeAlias = Annotated[
    OAuth2GrantTypeOAuth2PropertiesPatch | str, open_enum_validator(OAuth2GrantTypeOAuth2PropertiesPatch)
]
