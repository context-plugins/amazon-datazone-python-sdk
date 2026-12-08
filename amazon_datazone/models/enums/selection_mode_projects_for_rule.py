from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SelectionModeProjectsForRule(str, Enum):
    """The selection mode of the rule."""

    ALL = "ALL"
    SPECIFIC = "SPECIFIC"

    __str__ = str.__str__


SelectionModeProjectsForRuleOrStr: TypeAlias = Annotated[
    SelectionModeProjectsForRule | str, open_enum_validator(SelectionModeProjectsForRule)
]
