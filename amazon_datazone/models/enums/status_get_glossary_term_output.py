from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetGlossaryTermOutput(str, Enum):
    """The status of the business glossary term."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusGetGlossaryTermOutputOrStr: TypeAlias = Annotated[
    StatusGetGlossaryTermOutput | str, open_enum_validator(StatusGetGlossaryTermOutput)
]
