from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.additional_attributes_v2_domains_search_request import AdditionalAttributesV2DomainsSearchRequestOrStr
from .enums.search_scope import SearchScopeOrStr
from .filter_clause import FilterClause, FilterClauseDict
from .search_in_item import SearchInItem, SearchInItemDict
from .search_sort import SearchSort, SearchSortDict


class V2DomainsSearchRequest(SdkBaseModel):
    owning_project_identifier: Optional[str] = Field(default=UNSET, alias="owningProjectIdentifier")
    """The identifier of the owning project specified for the search."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return in a single call to Search. When the number of results to be listed is
    greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call
    to Search to list the next set of results."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of results is greater than the default value for the MaxResults parameter, or if you explicitly
    specify a value for MaxResults that is less than the number of results, the response includes a pagination token
    named NextToken. You can specify this NextToken value in a subsequent call to Search to list the next set of
    results."""

    search_scope: SearchScopeOrStr = Field(alias="searchScope")
    """The scope of the search."""

    search_text: Optional[str] = Field(default=UNSET, alias="searchText")
    """Specifies the text for which to search."""

    search_in: Optional[list[SearchInItem]] = Field(default=UNSET, alias="searchIn")
    """The details of the search."""

    filters: Optional[FilterClause] = UNSET
    """Exactly one member is set."""

    sort: Optional[SearchSort] = UNSET
    additional_attributes: Optional[list[AdditionalAttributesV2DomainsSearchRequestOrStr]] = Field(
        default=UNSET, alias="additionalAttributes"
    )
    """Specifies additional attributes for the Search action."""


class V2DomainsSearchRequestDict(TypedDict):
    owning_project_identifier: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    search_scope: SearchScopeOrStr
    search_text: NotRequired[str]
    search_in: NotRequired[list[SearchInItemDict]]
    filters: NotRequired[FilterClauseDict]
    sort: NotRequired[SearchSortDict]
    additional_attributes: NotRequired[list[AdditionalAttributesV2DomainsSearchRequestOrStr]]
