from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ValidateForComputeEnvironment(str, Enum):
    SPARK = "SPARK"
    ATHENA = "ATHENA"
    PYTHON = "PYTHON"

    __str__ = str.__str__


ValidateForComputeEnvironmentOrStr: TypeAlias = Annotated[
    ValidateForComputeEnvironment | str, open_enum_validator(ValidateForComputeEnvironment)
]
