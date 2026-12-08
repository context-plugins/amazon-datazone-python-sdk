from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregation_output_item import AggregationOutputItem, AggregationOutputItemDict


class AggregationOutput(SdkBaseModel):
    attribute: Optional[str] = UNSET
    """The attribute for this aggregation."""

    display_value: Optional[str] = Field(default=UNSET, alias="displayValue")
    """The display value of the aggregation output item."""

    items: Optional[list[AggregationOutputItem]] = UNSET
    """A list of aggregation output items."""


class AggregationOutputDict(TypedDict):
    attribute: NotRequired[str]
    display_value: NotRequired[str]
    items: NotRequired[list[AggregationOutputItemDict]]
