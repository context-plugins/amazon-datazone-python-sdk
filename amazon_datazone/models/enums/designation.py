from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Designation(str, Enum):
    """The designated role of a project member."""

    PROJECT_OWNER = "PROJECT_OWNER"
    PROJECT_CONTRIBUTOR = "PROJECT_CONTRIBUTOR"
    PROJECT_CATALOG_VIEWER = "PROJECT_CATALOG_VIEWER"
    PROJECT_CATALOG_CONSUMER = "PROJECT_CATALOG_CONSUMER"
    PROJECT_CATALOG_STEWARD = "PROJECT_CATALOG_STEWARD"
    USER_CREATED_DESIGNATION = "USER_CREATED_DESIGNATION"

    __str__ = str.__str__


DesignationOrStr: TypeAlias = Annotated[Designation | str, open_enum_validator(Designation)]
