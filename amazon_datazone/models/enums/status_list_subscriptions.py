from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListSubscriptions(str, Enum):
    APPROVED = "APPROVED"
    REVOKED = "REVOKED"
    CANCELLED = "CANCELLED"

    __str__ = str.__str__


StatusListSubscriptionsOrStr: TypeAlias = Annotated[
    StatusListSubscriptions | str, open_enum_validator(StatusListSubscriptions)
]
