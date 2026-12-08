from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetGlossaryOutput(str, Enum):
    """The status of the business glossary."""

    DISABLED = "DISABLED"
    ENABLED = "ENABLED"

    __str__ = str.__str__


StatusGetGlossaryOutputOrStr: TypeAlias = Annotated[
    StatusGetGlossaryOutput | str, open_enum_validator(StatusGetGlossaryOutput)
]
