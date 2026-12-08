from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.entity_type_post_time_series_data_points_output import EntityTypePostTimeSeriesDataPointsOutputOrStr
from .time_series_data_point_form_output import TimeSeriesDataPointFormOutput, TimeSeriesDataPointFormOutputDict


class PostTimeSeriesDataPointsOutput(SdkBaseModel):
    domain_id: Optional[str] = Field(default=UNSET, alias="domainId")
    """The ID of the Amazon DataZone domain in which you want to post time series data points."""

    entity_id: Optional[str] = Field(default=UNSET, alias="entityId")
    """The ID of the asset for which you want to post time series data points."""

    entity_type: Optional[EntityTypePostTimeSeriesDataPointsOutputOrStr] = Field(default=UNSET, alias="entityType")
    """The type of the asset for which you want to post data points."""

    forms: Optional[list[TimeSeriesDataPointFormOutput]] = UNSET
    """The forms that contain the data points that you have posted."""


class PostTimeSeriesDataPointsOutputDict(TypedDict):
    domain_id: NotRequired[str]
    entity_id: NotRequired[str]
    entity_type: NotRequired[EntityTypePostTimeSeriesDataPointsOutputOrStr]
    forms: NotRequired[list[TimeSeriesDataPointFormOutputDict]]
