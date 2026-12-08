from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusInprogress(str, Enum):
    """The status of the notebook export."""

    IN_PROGRESS = "IN_PROGRESS"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusInprogressOrStr: TypeAlias = Annotated[StatusInprogress | str, open_enum_validator(StatusInprogress)]
