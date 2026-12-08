from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRejectSubscriptionRequestOutput(str, Enum):
    """The status of the subscription request."""

    PENDING = "PENDING"
    ACCEPTED = "ACCEPTED"
    REJECTED = "REJECTED"

    __str__ = str.__str__


StatusRejectSubscriptionRequestOutputOrStr: TypeAlias = Annotated[
    StatusRejectSubscriptionRequestOutput | str, open_enum_validator(StatusRejectSubscriptionRequestOutput)
]
