from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DomainVersion(str, Enum):
    """The version of the domain that is created."""

    V1 = "V1"
    V2 = "V2"

    __str__ = str.__str__


DomainVersionOrStr: TypeAlias = Annotated[DomainVersion | str, open_enum_validator(DomainVersion)]
