from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy_grant_member import PolicyGrantMember, PolicyGrantMemberDict


class ListPolicyGrantsOutput(SdkBaseModel):
    grant_list: list[PolicyGrantMember] = Field(alias="grantList")
    """The results of this action - the listed grants."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of grants is greater than the default value for the MaxResults parameter, or if you explicitly
    specify a value for MaxResults that is less than the number of grants, the response includes a pagination token
    named NextToken. You can specify this NextToken value in a subsequent call to ListPolicyGrants to list the next set
    of grants."""


class ListPolicyGrantsOutputDict(TypedDict):
    grant_list: list[PolicyGrantMemberDict]
    next_token: NotRequired[str]
