from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UserType(str, Enum):
    """Specifies the user type for the SearchUserProfiles action."""

    SSO_USER = "SSO_USER"
    DATAZONE_USER = "DATAZONE_USER"
    DATAZONE_SSO_USER = "DATAZONE_SSO_USER"
    DATAZONE_IAM_USER = "DATAZONE_IAM_USER"

    __str__ = str.__str__


UserTypeOrStr: TypeAlias = Annotated[UserType | str, open_enum_validator(UserType)]
