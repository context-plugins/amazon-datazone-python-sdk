from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProjectDesignation(str, Enum):
    """The project designation of the project policy grant principal."""

    OWNER = "OWNER"
    CONTRIBUTOR = "CONTRIBUTOR"
    PROJECT_CATALOG_STEWARD = "PROJECT_CATALOG_STEWARD"
    USER_CREATED_DESIGNATION = "USER_CREATED_DESIGNATION"

    __str__ = str.__str__


ProjectDesignationOrStr: TypeAlias = Annotated[ProjectDesignation | str, open_enum_validator(ProjectDesignation)]
