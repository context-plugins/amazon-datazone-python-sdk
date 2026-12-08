from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGlossaryItem(str, Enum):
    """The business glossary status."""

    DISABLED = "DISABLED"
    ENABLED = "ENABLED"

    __str__ = str.__str__


StatusGlossaryItemOrStr: TypeAlias = Annotated[StatusGlossaryItem | str, open_enum_validator(StatusGlossaryItem)]
