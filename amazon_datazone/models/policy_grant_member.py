from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .policy_grant_detail import PolicyGrantDetail, PolicyGrantDetailDict
from .policy_grant_principal import PolicyGrantPrincipal, PolicyGrantPrincipalDict


class PolicyGrantMember(SdkBaseModel):
    principal: Optional[PolicyGrantPrincipal] = UNSET
    """Exactly one member is set."""

    detail: Optional[PolicyGrantDetail] = UNSET
    """Exactly one member is set."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """Specifies the timestamp at which policy grant member was created."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """Specifies the user who created the policy grant member."""

    grant_id: Optional[str] = Field(default=UNSET, alias="grantId")
    """The ID of the policy grant."""


class PolicyGrantMemberDict(TypedDict):
    principal: NotRequired[PolicyGrantPrincipalDict]
    detail: NotRequired[PolicyGrantDetailDict]
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    grant_id: NotRequired[str]
