from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGroupProfileSummary(str, Enum):
    """The status of a group profile."""

    ASSIGNED = "ASSIGNED"
    NOT_ASSIGNED = "NOT_ASSIGNED"

    __str__ = str.__str__


StatusGroupProfileSummaryOrStr: TypeAlias = Annotated[
    StatusGroupProfileSummary | str, open_enum_validator(StatusGroupProfileSummary)
]
