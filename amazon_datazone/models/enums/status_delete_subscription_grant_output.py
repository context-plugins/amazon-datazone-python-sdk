from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDeleteSubscriptionGrantOutput(str, Enum):
    """The status of the subscription grant that is deleted."""

    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    GRANT_FAILED = "GRANT_FAILED"
    REVOKE_FAILED = "REVOKE_FAILED"
    GRANT_AND_REVOKE_FAILED = "GRANT_AND_REVOKE_FAILED"
    COMPLETED = "COMPLETED"
    INACCESSIBLE = "INACCESSIBLE"

    __str__ = str.__str__


StatusDeleteSubscriptionGrantOutputOrStr: TypeAlias = Annotated[
    StatusDeleteSubscriptionGrantOutput | str, open_enum_validator(StatusDeleteSubscriptionGrantOutput)
]
