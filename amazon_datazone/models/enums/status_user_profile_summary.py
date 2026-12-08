from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUserProfileSummary(str, Enum):
    """The status of the user profile."""

    ASSIGNED = "ASSIGNED"
    NOT_ASSIGNED = "NOT_ASSIGNED"
    ACTIVATED = "ACTIVATED"
    DEACTIVATED = "DEACTIVATED"

    __str__ = str.__str__


StatusUserProfileSummaryOrStr: TypeAlias = Annotated[
    StatusUserProfileSummary | str, open_enum_validator(StatusUserProfileSummary)
]
