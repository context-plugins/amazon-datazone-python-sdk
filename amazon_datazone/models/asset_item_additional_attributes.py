from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .form_output import FormOutput, FormOutputDict
from .match_rationale_item import MatchRationaleItem, MatchRationaleItemDict
from .time_series_data_point_summary_form_output import (
    TimeSeriesDataPointSummaryFormOutput,
    TimeSeriesDataPointSummaryFormOutputDict,
)


class AssetItemAdditionalAttributes(SdkBaseModel):
    forms_output: Optional[list[FormOutput]] = Field(default=UNSET, alias="formsOutput")
    """The forms included in the additional attributes of an inventory asset."""

    read_only_forms_output: Optional[list[FormOutput]] = Field(default=UNSET, alias="readOnlyFormsOutput")
    """The read-only forms included in the additional attributes of an inventory asset."""

    latest_time_series_data_point_forms_output: Optional[list[TimeSeriesDataPointSummaryFormOutput]] = Field(
        default=UNSET, alias="latestTimeSeriesDataPointFormsOutput"
    )
    """The latest time series data points forms included in the additional attributes of an asset."""

    match_rationale: Optional[list[MatchRationaleItem]] = Field(default=UNSET, alias="matchRationale")
    """List of rationales indicating why this item was matched by search."""


class AssetItemAdditionalAttributesDict(TypedDict):
    forms_output: NotRequired[list[FormOutputDict]]
    read_only_forms_output: NotRequired[list[FormOutputDict]]
    latest_time_series_data_point_forms_output: NotRequired[list[TimeSeriesDataPointSummaryFormOutputDict]]
    match_rationale: NotRequired[list[MatchRationaleItemDict]]
