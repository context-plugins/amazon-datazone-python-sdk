from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AggregationOutputItem(SdkBaseModel):
    value: Optional[str] = UNSET
    """The attribute value of the aggregation output item."""

    count: Optional[int] = UNSET
    """The count of the aggregation output item."""

    display_value: Optional[str] = Field(default=UNSET, alias="displayValue")
    """The display value of the aggregation. If the attribute being aggregated corresponds to the id of a public
    resource, the service automatically resolves the id to the provided display value."""


class AggregationOutputItemDict(TypedDict):
    value: NotRequired[str]
    count: NotRequired[int]
    display_value: NotRequired[str]
