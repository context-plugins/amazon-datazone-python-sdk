from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGlossaryTermItem(str, Enum):
    """The status of the business glossary term."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusGlossaryTermItemOrStr: TypeAlias = Annotated[
    StatusGlossaryTermItem | str, open_enum_validator(StatusGlossaryTermItem)
]
