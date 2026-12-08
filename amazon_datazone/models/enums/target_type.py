from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetType(str, Enum):
    """The target type of the rule."""

    DOMAIN_UNIT = "DOMAIN_UNIT"

    __str__ = str.__str__


TargetTypeOrStr: TypeAlias = Annotated[TargetType | str, open_enum_validator(TargetType)]
