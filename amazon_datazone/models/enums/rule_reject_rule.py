from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RuleRejectRule(str, Enum):
    """Specifies whether you want to reject the top prediction for all targets or none."""

    ALL = "ALL"
    NONE = "NONE"

    __str__ = str.__str__


RuleRejectRuleOrStr: TypeAlias = Annotated[RuleRejectRule | str, open_enum_validator(RuleRejectRule)]
