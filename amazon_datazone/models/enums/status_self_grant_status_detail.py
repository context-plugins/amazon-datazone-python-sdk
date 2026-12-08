from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusSelfGrantStatusDetail(str, Enum):
    """The self granting status of the data source."""

    GRANT_PENDING = "GRANT_PENDING"
    REVOKE_PENDING = "REVOKE_PENDING"
    GRANT_IN_PROGRESS = "GRANT_IN_PROGRESS"
    REVOKE_IN_PROGRESS = "REVOKE_IN_PROGRESS"
    GRANTED = "GRANTED"
    GRANT_FAILED = "GRANT_FAILED"
    REVOKE_FAILED = "REVOKE_FAILED"

    __str__ = str.__str__


StatusSelfGrantStatusDetailOrStr: TypeAlias = Annotated[
    StatusSelfGrantStatusDetail | str, open_enum_validator(StatusSelfGrantStatusDetail)
]
