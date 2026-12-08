from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregation_output import AggregationOutput, AggregationOutputDict
from .search_result_item import SearchResultItem, SearchResultItemDict


class SearchListingsOutput(SdkBaseModel):
    items: Optional[list[SearchResultItem]] = UNSET
    """The results of the SearchListings action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of results is greater than the default value for the MaxResults parameter, or if you explicitly
    specify a value for MaxResults that is less than the number of results, the response includes a pagination token
    named NextToken. You can specify this NextToken value in a subsequent call to SearchListings to list the next set of
    results."""

    total_match_count: Optional[int] = Field(default=UNSET, alias="totalMatchCount")
    """Total number of search results."""

    aggregates: Optional[list[AggregationOutput]] = UNSET
    """Contains computed counts grouped by field values based on the requested aggregation attributes for the matching
    listings."""


class SearchListingsOutputDict(TypedDict):
    items: NotRequired[list[SearchResultItemDict]]
    next_token: NotRequired[str]
    total_match_count: NotRequired[int]
    aggregates: NotRequired[list[AggregationOutputDict]]
