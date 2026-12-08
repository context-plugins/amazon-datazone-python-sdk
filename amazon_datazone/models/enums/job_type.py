from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JobType(str, Enum):
    """The type of the job run."""

    LINEAGE = "LINEAGE"

    __str__ = str.__str__


JobTypeOrStr: TypeAlias = Annotated[JobType | str, open_enum_validator(JobType)]
