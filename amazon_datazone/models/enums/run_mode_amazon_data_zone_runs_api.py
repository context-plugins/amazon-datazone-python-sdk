from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RunModeAmazonDataZoneRunsApi(str, Enum):
    """The run mode of a job run."""

    SCHEDULED = "SCHEDULED"
    ON_DEMAND = "ON_DEMAND"

    __str__ = str.__str__


RunModeAmazonDataZoneRunsApiOrStr: TypeAlias = Annotated[
    RunModeAmazonDataZoneRunsApi | str, open_enum_validator(RunModeAmazonDataZoneRunsApi)
]
