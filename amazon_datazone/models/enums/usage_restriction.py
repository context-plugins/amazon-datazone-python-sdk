from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UsageRestriction(str, Enum):
    ASSET_GOVERNED_TERMS = "ASSET_GOVERNED_TERMS"

    __str__ = str.__str__


UsageRestrictionOrStr: TypeAlias = Annotated[UsageRestriction | str, open_enum_validator(UsageRestriction)]
