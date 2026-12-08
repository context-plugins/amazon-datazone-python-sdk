from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lineage_node_summary import LineageNodeSummary, LineageNodeSummaryDict


class ListLineageNodeHistoryOutput(SdkBaseModel):
    nodes: Optional[list[LineageNodeSummary]] = UNSET
    """The nodes returned by the ListLineageNodeHistory action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of history items is greater than the default value for the MaxResults parameter, or if you
    explicitly specify a value for MaxResults that is less than the number of items, the response includes a pagination
    token named NextToken. You can specify this NextToken value in a subsequent call to ListLineageNodeHistory to list
    the next set of items."""


class ListLineageNodeHistoryOutputDict(TypedDict):
    nodes: NotRequired[list[LineageNodeSummaryDict]]
    next_token: NotRequired[str]
