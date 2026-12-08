from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RelationDirection(str, Enum):
    """The direction to query."""

    IN = "IN"
    OUT = "OUT"

    __str__ = str.__str__


RelationDirectionOrStr: TypeAlias = Annotated[RelationDirection | str, open_enum_validator(RelationDirection)]
