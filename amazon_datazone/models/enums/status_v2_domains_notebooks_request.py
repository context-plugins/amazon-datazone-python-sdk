from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusV2DomainsNotebooksRequest(str, Enum):
    """The updated status of the notebook."""

    ACTIVE = "ACTIVE"
    ARCHIVED = "ARCHIVED"
    SYNC_IN_PROGRESS = "SYNC_IN_PROGRESS"
    SYNC_FAILED = "SYNC_FAILED"

    __str__ = str.__str__


StatusV2DomainsNotebooksRequestOrStr: TypeAlias = Annotated[
    StatusV2DomainsNotebooksRequest | str, open_enum_validator(StatusV2DomainsNotebooksRequest)
]
