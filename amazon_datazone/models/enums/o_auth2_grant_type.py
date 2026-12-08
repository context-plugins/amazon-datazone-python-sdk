from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OAuth2GrantType(str, Enum):
    """The OAuth2 grant type of the OAuth2 properties."""

    AUTHORIZATION_CODE = "AUTHORIZATION_CODE"
    CLIENT_CREDENTIALS = "CLIENT_CREDENTIALS"
    JWT_BEARER = "JWT_BEARER"

    __str__ = str.__str__


OAuth2GrantTypeOrStr: TypeAlias = Annotated[OAuth2GrantType | str, open_enum_validator(OAuth2GrantType)]
