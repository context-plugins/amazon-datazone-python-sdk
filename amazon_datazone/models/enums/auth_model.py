from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthModel(str, Enum):
    """The authentication type of a configurable action of a Amazon DataZone environment."""

    IAM = "IAM"
    HTTPS = "HTTPS"

    __str__ = str.__str__


AuthModelOrStr: TypeAlias = Annotated[AuthModel | str, open_enum_validator(AuthModel)]
