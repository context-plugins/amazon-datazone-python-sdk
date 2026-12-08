from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .environment_profile_summary import EnvironmentProfileSummary, EnvironmentProfileSummaryDict


class ListEnvironmentProfilesOutput(SdkBaseModel):
    items: list[EnvironmentProfileSummary]
    """The results of the ListEnvironmentProfiles action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of environment profiles is greater than the default value for the MaxResults parameter, or if you
    explicitly specify a value for MaxResults that is less than the number of environment profiles, the response
    includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to
    ListEnvironmentProfiles to list the next set of environment profiles."""


class ListEnvironmentProfilesOutputDict(TypedDict):
    items: list[EnvironmentProfileSummaryDict]
    next_token: NotRequired[str]
