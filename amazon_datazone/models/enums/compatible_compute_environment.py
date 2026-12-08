from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CompatibleComputeEnvironment(str, Enum):
    SPARK = "SPARK"
    ATHENA = "ATHENA"
    PYTHON = "PYTHON"

    __str__ = str.__str__


CompatibleComputeEnvironmentOrStr: TypeAlias = Annotated[
    CompatibleComputeEnvironment | str, open_enum_validator(CompatibleComputeEnvironment)
]
