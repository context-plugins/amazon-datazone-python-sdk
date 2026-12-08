from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EntityTypeAmazonDataZoneTimeSeriesDataPointsApi(str, Enum):
    """The type of the asset for which you want to get the data point."""

    ASSET = "ASSET"
    LISTING = "LISTING"

    __str__ = str.__str__


EntityTypeAmazonDataZoneTimeSeriesDataPointsApiOrStr: TypeAlias = Annotated[
    EntityTypeAmazonDataZoneTimeSeriesDataPointsApi | str,
    open_enum_validator(EntityTypeAmazonDataZoneTimeSeriesDataPointsApi),
]
