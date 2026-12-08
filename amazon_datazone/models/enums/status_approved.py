from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusApproved(str, Enum):
    """The status of the subscription."""

    APPROVED = "APPROVED"
    REVOKED = "REVOKED"
    CANCELLED = "CANCELLED"

    __str__ = str.__str__


StatusApprovedOrStr: TypeAlias = Annotated[StatusApproved | str, open_enum_validator(StatusApproved)]
