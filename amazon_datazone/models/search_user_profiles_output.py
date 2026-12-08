from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_profile_summary import UserProfileSummary, UserProfileSummaryDict


class SearchUserProfilesOutput(SdkBaseModel):
    items: Optional[list[UserProfileSummary]] = UNSET
    """The results of the SearchUserProfiles action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of results is greater than the default value for the MaxResults parameter, or if you explicitly
    specify a value for MaxResults that is less than the number of results, the response includes a pagination token
    named NextToken. You can specify this NextToken value in a subsequent call to SearchUserProfiles to list the next
    set of results."""


class SearchUserProfilesOutputDict(TypedDict):
    items: NotRequired[list[UserProfileSummaryDict]]
    next_token: NotRequired[str]
