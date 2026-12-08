from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnableSetting(str, Enum):
    """Specifies whether the data source is enabled."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


EnableSettingOrStr: TypeAlias = Annotated[EnableSetting | str, open_enum_validator(EnableSetting)]
