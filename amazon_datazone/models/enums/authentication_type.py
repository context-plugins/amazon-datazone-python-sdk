from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthenticationType(str, Enum):
    """The authentication type of a connection."""

    BASIC = "BASIC"
    OAUTH2 = "OAUTH2"
    CUSTOM = "CUSTOM"

    __str__ = str.__str__


AuthenticationTypeOrStr: TypeAlias = Annotated[AuthenticationType | str, open_enum_validator(AuthenticationType)]
