from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ListingStatus(str, Enum):
    """The status of an asset published in an Amazon DataZone catalog."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


ListingStatusOrStr: TypeAlias = Annotated[ListingStatus | str, open_enum_validator(ListingStatus)]
