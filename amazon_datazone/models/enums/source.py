from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Source(str, Enum):
    """The source of the resource tag of the project."""

    PROJECT = "PROJECT"
    PROJECT_PROFILE = "PROJECT_PROFILE"

    __str__ = str.__str__


SourceOrStr: TypeAlias = Annotated[Source | str, open_enum_validator(Source)]
