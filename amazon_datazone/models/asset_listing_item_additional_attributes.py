from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .match_rationale_item import MatchRationaleItem, MatchRationaleItemDict
from .time_series_data_point_summary_form_output import (
    TimeSeriesDataPointSummaryFormOutput,
    TimeSeriesDataPointSummaryFormOutputDict,
)


class AssetListingItemAdditionalAttributes(SdkBaseModel):
    forms: Optional[str] = UNSET
    """The metadata forms that form additional attributes of the metadata asset."""

    match_rationale: Optional[list[MatchRationaleItem]] = Field(default=UNSET, alias="matchRationale")
    """List of rationales indicating why this item was matched by search."""

    latest_time_series_data_point_forms: Optional[list[TimeSeriesDataPointSummaryFormOutput]] = Field(
        default=UNSET, alias="latestTimeSeriesDataPointForms"
    )
    """The latest time series data points forms included in the additional attributes of an asset."""


class AssetListingItemAdditionalAttributesDict(TypedDict):
    forms: NotRequired[str]
    match_rationale: NotRequired[list[MatchRationaleItemDict]]
    latest_time_series_data_point_forms: NotRequired[list[TimeSeriesDataPointSummaryFormOutputDict]]
