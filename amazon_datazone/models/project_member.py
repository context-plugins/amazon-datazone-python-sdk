from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.designation import DesignationOrStr
from .member_details import MemberDetails, MemberDetailsDict


class ProjectMember(SdkBaseModel):
    member_details: MemberDetails = Field(alias="memberDetails")
    """Exactly one member is set."""

    designation: DesignationOrStr
    """The designated role of a project member."""

    user_created_designation_id: Optional[str] = Field(default=UNSET, alias="userCreatedDesignationId")
    """The ID of the user-created designation held by the project member when designation is
    USER_CREATED_DESIGNATION."""


class ProjectMemberDict(TypedDict):
    member_details: MemberDetailsDict
    designation: DesignationOrStr
    user_created_designation_id: NotRequired[str]
