from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonDataZoneMetadataGenerationRunsApi(str, Enum):
    """The status of the metadata generation run."""

    SUBMITTED = "SUBMITTED"
    IN_PROGRESS = "IN_PROGRESS"
    CANCELED = "CANCELED"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    PARTIALLY_SUCCEEDED = "PARTIALLY_SUCCEEDED"

    __str__ = str.__str__


StatusAmazonDataZoneMetadataGenerationRunsApiOrStr: TypeAlias = Annotated[
    StatusAmazonDataZoneMetadataGenerationRunsApi | str,
    open_enum_validator(StatusAmazonDataZoneMetadataGenerationRunsApi),
]
