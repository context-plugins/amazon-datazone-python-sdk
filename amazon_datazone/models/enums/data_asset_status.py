from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataAssetStatus(str, Enum):
    """The status of the asset included in the data source run activity."""

    FAILED = "FAILED"
    PUBLISHING_FAILED = "PUBLISHING_FAILED"
    SUCCEEDED_CREATED = "SUCCEEDED_CREATED"
    SUCCEEDED_UPDATED = "SUCCEEDED_UPDATED"
    SKIPPED_ALREADY_IMPORTED = "SKIPPED_ALREADY_IMPORTED"
    SKIPPED_ARCHIVED = "SKIPPED_ARCHIVED"
    SKIPPED_NO_ACCESS = "SKIPPED_NO_ACCESS"
    UNCHANGED = "UNCHANGED"

    __str__ = str.__str__


DataAssetStatusOrStr: TypeAlias = Annotated[DataAssetStatus | str, open_enum_validator(DataAssetStatus)]
