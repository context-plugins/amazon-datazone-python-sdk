from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_group_profile_summary import StatusGroupProfileSummaryOrStr


class GroupProfileSummary(SdkBaseModel):
    domain_id: Optional[str] = Field(default=UNSET, alias="domainId")
    """The ID of the Amazon DataZone domain of a group profile."""

    id: Optional[str] = UNSET
    """The ID of a group profile."""

    status: Optional[StatusGroupProfileSummaryOrStr] = UNSET
    """The status of a group profile."""

    group_name: Optional[str] = Field(default=UNSET, alias="groupName")
    """The group name of a group profile."""

    role_principal_arn: Optional[str] = Field(default=UNSET, alias="rolePrincipalArn")
    """The ARN of the IAM role principal. This role is associated with the group profile."""

    role_principal_id: Optional[str] = Field(default=UNSET, alias="rolePrincipalId")
    """The unique identifier of the IAM role principal. This principal is associated with the group profile."""


class GroupProfileSummaryDict(TypedDict):
    domain_id: NotRequired[str]
    id: NotRequired[str]
    status: NotRequired[StatusGroupProfileSummaryOrStr]
    group_name: NotRequired[str]
    role_principal_arn: NotRequired[str]
    role_principal_id: NotRequired[str]
