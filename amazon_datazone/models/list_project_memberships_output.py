from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .project_member import ProjectMember, ProjectMemberDict


class ListProjectMembershipsOutput(SdkBaseModel):
    members: list[ProjectMember]
    """The members of the project."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of memberships is greater than the default value for the MaxResults parameter, or if you
    explicitly specify a value for MaxResults that is less than the number of memberships, the response includes a
    pagination token named NextToken. You can specify this NextToken value in a subsequent call to
    ListProjectMemberships to list the next set of memberships."""


class ListProjectMembershipsOutputDict(TypedDict):
    members: list[ProjectMemberDict]
    next_token: NotRequired[str]
