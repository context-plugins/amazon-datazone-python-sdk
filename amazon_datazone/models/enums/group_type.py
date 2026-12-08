from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GroupType(str, Enum):
    """The group type for which to search."""

    SSO_GROUP = "SSO_GROUP"
    DATAZONE_SSO_GROUP = "DATAZONE_SSO_GROUP"
    IAM_ROLE_SESSION_GROUP = "IAM_ROLE_SESSION_GROUP"

    __str__ = str.__str__


GroupTypeOrStr: TypeAlias = Annotated[GroupType | str, open_enum_validator(GroupType)]
