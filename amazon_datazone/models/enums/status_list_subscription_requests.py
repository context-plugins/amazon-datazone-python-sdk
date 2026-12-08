from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListSubscriptionRequests(str, Enum):
    PENDING = "PENDING"
    ACCEPTED = "ACCEPTED"
    REJECTED = "REJECTED"

    __str__ = str.__str__


StatusListSubscriptionRequestsOrStr: TypeAlias = Annotated[
    StatusListSubscriptionRequests | str, open_enum_validator(StatusListSubscriptionRequests)
]
