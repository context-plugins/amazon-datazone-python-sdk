from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_profile_summary import GroupProfileSummary, GroupProfileSummaryDict


class SearchGroupProfilesOutput(SdkBaseModel):
    items: Optional[list[GroupProfileSummary]] = UNSET
    """The results of the SearchGroupProfiles action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of results is greater than the default value for the MaxResults parameter, or if you explicitly
    specify a value for MaxResults that is less than the number of results, the response includes a pagination token
    named NextToken. You can specify this NextToken value in a subsequent call to SearchGroupProfiles to list the next
    set of results."""


class SearchGroupProfilesOutputDict(TypedDict):
    items: NotRequired[list[GroupProfileSummaryDict]]
    next_token: NotRequired[str]
