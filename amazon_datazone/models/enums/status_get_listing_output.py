from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetListingOutput(str, Enum):
    """The status of the listing."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusGetListingOutputOrStr: TypeAlias = Annotated[
    StatusGetListingOutput | str, open_enum_validator(StatusGetListingOutput)
]
