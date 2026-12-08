from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetGroupProfileOutput(str, Enum):
    """The identifier of the group profile."""

    ASSIGNED = "ASSIGNED"
    NOT_ASSIGNED = "NOT_ASSIGNED"

    __str__ = str.__str__


StatusGetGroupProfileOutputOrStr: TypeAlias = Annotated[
    StatusGetGroupProfileOutput | str, open_enum_validator(StatusGetGroupProfileOutput)
]
