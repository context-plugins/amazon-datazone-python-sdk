from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeGetUserProfile(str, Enum):
    IAM = "IAM"
    SSO = "SSO"

    __str__ = str.__str__


TypeGetUserProfileOrStr: TypeAlias = Annotated[TypeGetUserProfile | str, open_enum_validator(TypeGetUserProfile)]
