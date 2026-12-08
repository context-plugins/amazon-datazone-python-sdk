from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DesignationType(str, Enum):
    """The classification of this designation. Valid values: MANAGED — System-defined designations that cannot be
    modified or deleted. USER_CREATED — Designations created through CreateDesignation."""

    MANAGED = "MANAGED"
    USER_CREATED = "USER_CREATED"

    __str__ = str.__str__


DesignationTypeOrStr: TypeAlias = Annotated[DesignationType | str, open_enum_validator(DesignationType)]
