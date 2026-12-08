from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateSubscriptionGrantStatusOutput(str, Enum):
    """The status to be updated as part of the UpdateSubscriptionGrantStatus action."""

    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    GRANT_FAILED = "GRANT_FAILED"
    REVOKE_FAILED = "REVOKE_FAILED"
    GRANT_AND_REVOKE_FAILED = "GRANT_AND_REVOKE_FAILED"
    COMPLETED = "COMPLETED"
    INACCESSIBLE = "INACCESSIBLE"

    __str__ = str.__str__


StatusUpdateSubscriptionGrantStatusOutputOrStr: TypeAlias = Annotated[
    StatusUpdateSubscriptionGrantStatusOutput | str, open_enum_validator(StatusUpdateSubscriptionGrantStatusOutput)
]
