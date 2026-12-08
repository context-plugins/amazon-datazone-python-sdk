from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.policy_type import PolicyTypeOrStr
from .policy_grant_detail import PolicyGrantDetail, PolicyGrantDetailDict
from .policy_grant_principal import PolicyGrantPrincipal, PolicyGrantPrincipalDict


class V2DomainsPoliciesManagedEntityIdentifierAddGrantRequest(SdkBaseModel):
    policy_type: PolicyTypeOrStr = Field(alias="policyType")
    """The type of policy that you want to grant."""

    principal: PolicyGrantPrincipal
    """Exactly one member is set."""

    detail: PolicyGrantDetail
    """Exactly one member is set."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that is provided to ensure the idempotency of the request."""


class V2DomainsPoliciesManagedEntityIdentifierAddGrantRequestDict(TypedDict):
    policy_type: PolicyTypeOrStr
    principal: PolicyGrantPrincipalDict
    detail: PolicyGrantDetailDict
    client_token: NotRequired[str]
