from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EntityTypePostTimeSeriesDataPointsOutput(str, Enum):
    """The type of the asset for which you want to post data points."""

    ASSET = "ASSET"
    LISTING = "LISTING"

    __str__ = str.__str__


EntityTypePostTimeSeriesDataPointsOutputOrStr: TypeAlias = Annotated[
    EntityTypePostTimeSeriesDataPointsOutput | str, open_enum_validator(EntityTypePostTimeSeriesDataPointsOutput)
]
