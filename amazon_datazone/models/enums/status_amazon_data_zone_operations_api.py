from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonDataZoneOperationsApi(str, Enum):
    """Specifies the status of the subscription request."""

    PENDING = "PENDING"
    ACCEPTED = "ACCEPTED"
    REJECTED = "REJECTED"

    __str__ = str.__str__


StatusAmazonDataZoneOperationsApiOrStr: TypeAlias = Annotated[
    StatusAmazonDataZoneOperationsApi | str, open_enum_validator(StatusAmazonDataZoneOperationsApi)
]
