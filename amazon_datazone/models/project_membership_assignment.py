from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.designation_v2_domains_projects_create_membership_request import (
    DesignationV2DomainsProjectsCreateMembershipRequestOrStr,
)
from .member import Member, MemberDict


class ProjectMembershipAssignment(SdkBaseModel):
    member: Member
    """Exactly one member is set."""

    designation: DesignationV2DomainsProjectsCreateMembershipRequestOrStr
    """The designation of the project membership."""

    user_created_designation_id: Optional[str] = Field(default=UNSET, alias="userCreatedDesignationId")
    """The ID of the user-created designation to assign to this member when creating the project. Required when
    designation is USER_CREATED_DESIGNATION; must not be provided otherwise."""


class ProjectMembershipAssignmentDict(TypedDict):
    member: MemberDict
    designation: DesignationV2DomainsProjectsCreateMembershipRequestOrStr
    user_created_designation_id: NotRequired[str]
