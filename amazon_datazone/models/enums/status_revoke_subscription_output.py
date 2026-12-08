from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRevokeSubscriptionOutput(str, Enum):
    """The status of the revoked subscription."""

    APPROVED = "APPROVED"
    REVOKED = "REVOKED"
    CANCELLED = "CANCELLED"

    __str__ = str.__str__


StatusRevokeSubscriptionOutputOrStr: TypeAlias = Annotated[
    StatusRevokeSubscriptionOutput | str, open_enum_validator(StatusRevokeSubscriptionOutput)
]
