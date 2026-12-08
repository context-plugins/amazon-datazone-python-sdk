from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .project_profile_summary import ProjectProfileSummary, ProjectProfileSummaryDict


class ListProjectProfilesOutput(SdkBaseModel):
    items: Optional[list[ProjectProfileSummary]] = UNSET
    """The results of the ListProjectProfiles action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of project profiles is greater than the default value for the MaxResults parameter, or if you
    explicitly specify a value for MaxResults that is less than the number of project profiles, the response includes a
    pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListProjectProfiles
    to list the next set of project profiles."""


class ListProjectProfilesOutputDict(TypedDict):
    items: NotRequired[list[ProjectProfileSummaryDict]]
    next_token: NotRequired[str]
