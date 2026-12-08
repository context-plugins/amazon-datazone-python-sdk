from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RunMode(str, Enum):
    """The mode of the job run."""

    SCHEDULED = "SCHEDULED"
    ON_DEMAND = "ON_DEMAND"

    __str__ = str.__str__


RunModeOrStr: TypeAlias = Annotated[RunMode | str, open_enum_validator(RunMode)]
