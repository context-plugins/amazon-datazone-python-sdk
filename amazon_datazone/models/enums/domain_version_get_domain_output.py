from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DomainVersionGetDomainOutput(str, Enum):
    """The version of the domain."""

    V1 = "V1"
    V2 = "V2"

    __str__ = str.__str__


DomainVersionGetDomainOutputOrStr: TypeAlias = Annotated[
    DomainVersionGetDomainOutput | str, open_enum_validator(DomainVersionGetDomainOutput)
]
