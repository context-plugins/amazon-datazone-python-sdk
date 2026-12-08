from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImportStatus(str, Enum):
    """The import status that's part of the run lineage summary of a data source."""

    IN_PROGRESS = "IN_PROGRESS"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"
    PARTIALLY_SUCCEEDED = "PARTIALLY_SUCCEEDED"

    __str__ = str.__str__


ImportStatusOrStr: TypeAlias = Annotated[ImportStatus | str, open_enum_validator(ImportStatus)]
