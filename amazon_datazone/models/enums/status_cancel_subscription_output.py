from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCancelSubscriptionOutput(str, Enum):
    """The status of the request to cancel the subscription."""

    APPROVED = "APPROVED"
    REVOKED = "REVOKED"
    CANCELLED = "CANCELLED"

    __str__ = str.__str__


StatusCancelSubscriptionOutputOrStr: TypeAlias = Annotated[
    StatusCancelSubscriptionOutput | str, open_enum_validator(StatusCancelSubscriptionOutput)
]
