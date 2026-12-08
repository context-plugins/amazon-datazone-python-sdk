from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusFormTypeData(str, Enum):
    """The status of the form type."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusFormTypeDataOrStr: TypeAlias = Annotated[StatusFormTypeData | str, open_enum_validator(StatusFormTypeData)]
