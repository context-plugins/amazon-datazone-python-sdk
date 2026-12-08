from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnableSettingDeleteDataSourceOutput(str, Enum):
    """The enable setting of the data source that specifies whether the data source is enabled or disabled."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


EnableSettingDeleteDataSourceOutputOrStr: TypeAlias = Annotated[
    EnableSettingDeleteDataSourceOutput | str, open_enum_validator(EnableSettingDeleteDataSourceOutput)
]
