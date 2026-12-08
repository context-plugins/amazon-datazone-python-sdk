from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Role(str, Enum):
    """The role of the resource mentioned in a notification."""

    PROJECT_OWNER = "PROJECT_OWNER"
    PROJECT_CONTRIBUTOR = "PROJECT_CONTRIBUTOR"
    PROJECT_VIEWER = "PROJECT_VIEWER"
    DOMAIN_OWNER = "DOMAIN_OWNER"
    PROJECT_SUBSCRIBER = "PROJECT_SUBSCRIBER"

    __str__ = str.__str__


RoleOrStr: TypeAlias = Annotated[Role | str, open_enum_validator(Role)]
