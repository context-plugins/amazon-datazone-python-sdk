from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnableSettingVariantIszwqb(str, Enum):
    """The enable setting to be updated as part of the UpdateDataSource action."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


EnableSettingVariantIszwqbOrStr: TypeAlias = Annotated[
    EnableSettingVariantIszwqb | str, open_enum_validator(EnableSettingVariantIszwqb)
]
