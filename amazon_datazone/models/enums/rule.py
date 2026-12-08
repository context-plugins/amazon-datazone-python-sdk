from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Rule(str, Enum):
    """Specifies whether you want to accept the top prediction for all targets or none."""

    ALL = "ALL"
    NONE = "NONE"

    __str__ = str.__str__


RuleOrStr: TypeAlias = Annotated[Rule | str, open_enum_validator(Rule)]
