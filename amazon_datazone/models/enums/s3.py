from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class S3(str, Enum):
    READ = "READ"
    WRITE = "WRITE"

    __str__ = str.__str__


S3OrStr: TypeAlias = Annotated[S3 | str, open_enum_validator(S3)]
