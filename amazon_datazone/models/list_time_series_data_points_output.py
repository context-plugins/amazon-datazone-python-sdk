from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .time_series_data_point_summary_form_output import (
    TimeSeriesDataPointSummaryFormOutput,
    TimeSeriesDataPointSummaryFormOutputDict,
)


class ListTimeSeriesDataPointsOutput(SdkBaseModel):
    items: Optional[list[TimeSeriesDataPointSummaryFormOutput]] = UNSET
    """The results of the ListTimeSeriesDataPoints action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of data points is greater than the default value for the MaxResults parameter, or if you
    explicitly specify a value for MaxResults that is less than the number of data points, the response includes a
    pagination token named NextToken. You can specify this NextToken value in a subsequent call to
    ListTimeSeriesDataPoints to list the next set of data points."""


class ListTimeSeriesDataPointsOutputDict(TypedDict):
    items: NotRequired[list[TimeSeriesDataPointSummaryFormOutputDict]]
    next_token: NotRequired[str]
