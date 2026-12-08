from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.user_type import UserTypeOrStr


class V2DomainsSearchUserProfilesRequest(SdkBaseModel):
    user_type: UserTypeOrStr = Field(alias="userType")
    """Specifies the user type for the SearchUserProfiles action."""

    search_text: Optional[str] = Field(default=UNSET, alias="searchText")
    """Specifies the text for which to search."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return in a single call to SearchUserProfiles. When the number of results to be
    listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a
    subsequent call to SearchUserProfiles to list the next set of results."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of results is greater than the default value for the MaxResults parameter, or if you explicitly
    specify a value for MaxResults that is less than the number of results, the response includes a pagination token
    named NextToken. You can specify this NextToken value in a subsequent call to SearchUserProfiles to list the next
    set of results."""


class V2DomainsSearchUserProfilesRequestDict(TypedDict):
    user_type: UserTypeOrStr
    search_text: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
