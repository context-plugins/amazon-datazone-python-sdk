from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetTypeListRules(str, Enum):
    DOMAIN_UNIT = "DOMAIN_UNIT"

    __str__ = str.__str__


TargetTypeListRulesOrStr: TypeAlias = Annotated[TargetTypeListRules | str, open_enum_validator(TargetTypeListRules)]
