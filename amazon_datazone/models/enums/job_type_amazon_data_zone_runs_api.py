from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JobTypeAmazonDataZoneRunsApi(str, Enum):
    """The job type of a job run."""

    LINEAGE = "LINEAGE"

    __str__ = str.__str__


JobTypeAmazonDataZoneRunsApiOrStr: TypeAlias = Annotated[
    JobTypeAmazonDataZoneRunsApi | str, open_enum_validator(JobTypeAmazonDataZoneRunsApi)
]
