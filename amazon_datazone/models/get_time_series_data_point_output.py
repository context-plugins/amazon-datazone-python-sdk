from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.entity_type_amazon_data_zone_time_series_data_points_api import (
    EntityTypeAmazonDataZoneTimeSeriesDataPointsApiOrStr,
)
from .time_series_data_point_form_output import TimeSeriesDataPointFormOutput, TimeSeriesDataPointFormOutputDict


class GetTimeSeriesDataPointOutput(SdkBaseModel):
    domain_id: Optional[str] = Field(default=UNSET, alias="domainId")
    """The ID of the Amazon DataZone domain that houses the asset data point that you want to get."""

    entity_id: Optional[str] = Field(default=UNSET, alias="entityId")
    """The ID of the asset for which you want to get the data point."""

    entity_type: Optional[EntityTypeAmazonDataZoneTimeSeriesDataPointsApiOrStr] = Field(
        default=UNSET, alias="entityType"
    )
    """The type of the asset for which you want to get the data point."""

    form_name: Optional[str] = Field(default=UNSET, alias="formName")
    """The name of the time series form that houses the data point that you want to get."""

    form: Optional[TimeSeriesDataPointFormOutput] = UNSET


class GetTimeSeriesDataPointOutputDict(TypedDict):
    domain_id: NotRequired[str]
    entity_id: NotRequired[str]
    entity_type: NotRequired[EntityTypeAmazonDataZoneTimeSeriesDataPointsApiOrStr]
    form_name: NotRequired[str]
    form: NotRequired[TimeSeriesDataPointFormOutputDict]
