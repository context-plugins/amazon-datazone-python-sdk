from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DomainVersionDomainSummary(str, Enum):
    """The domain version."""

    V1 = "V1"
    V2 = "V2"

    __str__ = str.__str__


DomainVersionDomainSummaryOrStr: TypeAlias = Annotated[
    DomainVersionDomainSummary | str, open_enum_validator(DomainVersionDomainSummary)
]
