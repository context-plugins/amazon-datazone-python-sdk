from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.policy_type_v2_domains_policies_managed_entity_identifier_remove_grant_request import (
    PolicyTypeV2DomainsPoliciesManagedEntityIdentifierRemoveGrantRequestOrStr,
)
from .policy_grant_principal import PolicyGrantPrincipal, PolicyGrantPrincipalDict


class V2DomainsPoliciesManagedEntityIdentifierRemoveGrantRequest(SdkBaseModel):
    policy_type: PolicyTypeV2DomainsPoliciesManagedEntityIdentifierRemoveGrantRequestOrStr = Field(alias="policyType")
    """The type of the policy that you want to remove."""

    principal: PolicyGrantPrincipal
    """Exactly one member is set."""

    grant_identifier: Optional[str] = Field(default=UNSET, alias="grantIdentifier")
    """The ID of the policy grant that is to be removed from a specified entity."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that is provided to ensure the idempotency of the request."""


class V2DomainsPoliciesManagedEntityIdentifierRemoveGrantRequestDict(TypedDict):
    policy_type: PolicyTypeV2DomainsPoliciesManagedEntityIdentifierRemoveGrantRequestOrStr
    principal: PolicyGrantPrincipalDict
    grant_identifier: NotRequired[str]
    client_token: NotRequired[str]
