from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .search_inventory_result_item import SearchInventoryResultItem, SearchInventoryResultItemDict


class SearchOutput(SdkBaseModel):
    items: Optional[list[SearchInventoryResultItem]] = UNSET
    """The results of the Search action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of results is greater than the default value for the MaxResults parameter, or if you explicitly
    specify a value for MaxResults that is less than the number of results, the response includes a pagination token
    named NextToken. You can specify this NextToken value in a subsequent call to Search to list the next set of
    results."""

    total_match_count: Optional[int] = Field(default=UNSET, alias="totalMatchCount")
    """Total number of search results."""


class SearchOutputDict(TypedDict):
    items: NotRequired[list[SearchInventoryResultItemDict]]
    next_token: NotRequired[str]
    total_match_count: NotRequired[int]
