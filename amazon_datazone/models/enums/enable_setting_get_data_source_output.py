from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnableSettingGetDataSourceOutput(str, Enum):
    """Specifies whether this data source is enabled or not."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


EnableSettingGetDataSourceOutputOrStr: TypeAlias = Annotated[
    EnableSettingGetDataSourceOutput | str, open_enum_validator(EnableSettingGetDataSourceOutput)
]
