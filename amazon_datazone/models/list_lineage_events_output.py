from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lineage_event_summary import LineageEventSummary, LineageEventSummaryDict


class ListLineageEventsOutput(SdkBaseModel):
    items: Optional[list[LineageEventSummary]] = UNSET
    """The results of the ListLineageEvents action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of lineage events is greater than the default value for the MaxResults parameter, or if you
    explicitly specify a value for MaxResults that is less than the number of lineage events, the response includes a
    pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListLineageEvents to
    list the next set of lineage events."""


class ListLineageEventsOutputDict(TypedDict):
    items: NotRequired[list[LineageEventSummaryDict]]
    next_token: NotRequired[str]
