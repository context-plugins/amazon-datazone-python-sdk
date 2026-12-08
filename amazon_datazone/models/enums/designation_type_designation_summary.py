from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DesignationTypeDesignationSummary(str, Enum):
    """The classification of this designation. Valid values: MANAGED — System-defined designation. USER_CREATED —
    User-created designation."""

    MANAGED = "MANAGED"
    USER_CREATED = "USER_CREATED"

    __str__ = str.__str__


DesignationTypeDesignationSummaryOrStr: TypeAlias = Annotated[
    DesignationTypeDesignationSummary | str, open_enum_validator(DesignationTypeDesignationSummary)
]
