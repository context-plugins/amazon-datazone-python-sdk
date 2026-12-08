from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_unit_policy_grant_principal import DomainUnitPolicyGrantPrincipal, DomainUnitPolicyGrantPrincipalDict
from .group_policy_grant_principal import GroupPolicyGrantPrincipal, GroupPolicyGrantPrincipalDict
from .project_policy_grant_principal import ProjectPolicyGrantPrincipal, ProjectPolicyGrantPrincipalDict
from .user_policy_grant_principal import UserPolicyGrantPrincipal, UserPolicyGrantPrincipalDict


class PolicyGrantPrincipal(SdkBaseModel):
    """Exactly one member is set."""

    user: Optional[UserPolicyGrantPrincipal] = UNSET
    """Exactly one member is set."""

    group: Optional[GroupPolicyGrantPrincipal] = UNSET
    """Exactly one member is set."""

    project: Optional[ProjectPolicyGrantPrincipal] = UNSET
    domain_unit: Optional[DomainUnitPolicyGrantPrincipal] = Field(default=UNSET, alias="domainUnit")


class PolicyGrantPrincipalDict(TypedDict):
    user: NotRequired[UserPolicyGrantPrincipalDict]
    group: NotRequired[GroupPolicyGrantPrincipalDict]
    project: NotRequired[ProjectPolicyGrantPrincipalDict]
    domain_unit: NotRequired[DomainUnitPolicyGrantPrincipalDict]
