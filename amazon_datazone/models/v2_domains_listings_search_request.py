from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregation_list_item import AggregationListItem, AggregationListItemDict
from .enums.additional_attribute import AdditionalAttributeOrStr
from .filter_clause import FilterClause, FilterClauseDict
from .search_in_item import SearchInItem, SearchInItemDict
from .search_sort import SearchSort, SearchSortDict


class V2DomainsListingsSearchRequest(SdkBaseModel):
    search_text: Optional[str] = Field(default=UNSET, alias="searchText")
    """Specifies the text for which to search."""

    search_in: Optional[list[SearchInItem]] = Field(default=UNSET, alias="searchIn")
    """The details of the search."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return in a single call to SearchListings. When the number of results to be
    listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a
    subsequent call to SearchListings to list the next set of results."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of results is greater than the default value for the MaxResults parameter, or if you explicitly
    specify a value for MaxResults that is less than the number of results, the response includes a pagination token
    named NextToken. You can specify this NextToken value in a subsequent call to SearchListings to list the next set of
    results."""

    filters: Optional[FilterClause] = UNSET
    """Exactly one member is set."""

    aggregations: Optional[list[AggregationListItem]] = UNSET
    """Enables you to specify one or more attributes to compute and return counts grouped by field values."""

    sort: Optional[SearchSort] = UNSET
    additional_attributes: Optional[list[AdditionalAttributeOrStr]] = Field(default=UNSET, alias="additionalAttributes")
    """Specifies additional attributes for the search."""


class V2DomainsListingsSearchRequestDict(TypedDict):
    search_text: NotRequired[str]
    search_in: NotRequired[list[SearchInItemDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    filters: NotRequired[FilterClauseDict]
    aggregations: NotRequired[list[AggregationListItemDict]]
    sort: NotRequired[SearchSortDict]
    additional_attributes: NotRequired[list[AdditionalAttributeOrStr]]
