from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .project_summary import ProjectSummary, ProjectSummaryDict


class ListProjectsOutput(SdkBaseModel):
    items: Optional[list[ProjectSummary]] = UNSET
    """The results of the ListProjects action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of projects is greater than the default value for the MaxResults parameter, or if you explicitly
    specify a value for MaxResults that is less than the number of projects, the response includes a pagination token
    named NextToken. You can specify this NextToken value in a subsequent call to ListProjects to list the next set of
    projects."""


class ListProjectsOutputDict(TypedDict):
    items: NotRequired[list[ProjectSummaryDict]]
    next_token: NotRequired[str]
