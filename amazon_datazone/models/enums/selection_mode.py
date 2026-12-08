from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SelectionMode(str, Enum):
    """The selection mode for the rule."""

    ALL = "ALL"
    SPECIFIC = "SPECIFIC"

    __str__ = str.__str__


SelectionModeOrStr: TypeAlias = Annotated[SelectionMode | str, open_enum_validator(SelectionMode)]
