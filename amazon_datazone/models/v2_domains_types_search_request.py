from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.search_scope_v2_domains_types_search_request import SearchScopeV2DomainsTypesSearchRequestOrStr
from .filter_clause import FilterClause, FilterClauseDict
from .search_in_item import SearchInItem, SearchInItemDict
from .search_sort import SearchSort, SearchSortDict


class V2DomainsTypesSearchRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return in a single call to SearchTypes. When the number of results to be listed
    is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent
    call to SearchTypes to list the next set of results."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of results is greater than the default value for the MaxResults parameter, or if you explicitly
    specify a value for MaxResults that is less than the number of results, the response includes a pagination token
    named NextToken. You can specify this NextToken value in a subsequent call to SearchTypes to list the next set of
    results."""

    search_scope: SearchScopeV2DomainsTypesSearchRequestOrStr = Field(alias="searchScope")
    """Specifies the scope of the search for types."""

    search_text: Optional[str] = Field(default=UNSET, alias="searchText")
    """Specifies the text for which to search."""

    search_in: Optional[list[SearchInItem]] = Field(default=UNSET, alias="searchIn")
    """The details of the search."""

    filters: Optional[FilterClause] = UNSET
    """Exactly one member is set."""

    sort: Optional[SearchSort] = UNSET
    managed: bool
    """Specifies whether the search is managed."""


class V2DomainsTypesSearchRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    search_scope: SearchScopeV2DomainsTypesSearchRequestOrStr
    search_text: NotRequired[str]
    search_in: NotRequired[list[SearchInItemDict]]
    filters: NotRequired[FilterClauseDict]
    sort: NotRequired[SearchSortDict]
    managed: bool
