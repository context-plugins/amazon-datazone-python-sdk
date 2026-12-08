from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AggregationListItem(SdkBaseModel):
    attribute: str
    """An attribute on which to compute aggregations."""

    display_value: Optional[str] = Field(default=UNSET, alias="displayValue")
    """The display value of the aggregation list item. Supported values include value and glossaryTerm.name."""


class AggregationListItemDict(TypedDict):
    attribute: str
    display_value: NotRequired[str]
