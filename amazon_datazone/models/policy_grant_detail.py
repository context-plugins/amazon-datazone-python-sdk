from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .add_to_project_member_pool_policy_grant_detail import (
    AddToProjectMemberPoolPolicyGrantDetail,
    AddToProjectMemberPoolPolicyGrantDetailDict,
)
from .create_asset_type_policy_grant_detail import (
    CreateAssetTypePolicyGrantDetail,
    CreateAssetTypePolicyGrantDetailDict,
)
from .create_domain_unit_policy_grant_detail import (
    CreateDomainUnitPolicyGrantDetail,
    CreateDomainUnitPolicyGrantDetailDict,
)
from .create_environment_profile_policy_grant_detail import (
    CreateEnvironmentProfilePolicyGrantDetail,
    CreateEnvironmentProfilePolicyGrantDetailDict,
)
from .create_form_type_policy_grant_detail import CreateFormTypePolicyGrantDetail, CreateFormTypePolicyGrantDetailDict
from .create_glossary_policy_grant_detail import CreateGlossaryPolicyGrantDetail, CreateGlossaryPolicyGrantDetailDict
from .create_project_from_project_profile_policy_grant_detail import (
    CreateProjectFromProjectProfilePolicyGrantDetail,
    CreateProjectFromProjectProfilePolicyGrantDetailDict,
)
from .create_project_policy_grant_detail import CreateProjectPolicyGrantDetail, CreateProjectPolicyGrantDetailDict
from .override_domain_unit_owners_policy_grant_detail import (
    OverrideDomainUnitOwnersPolicyGrantDetail,
    OverrideDomainUnitOwnersPolicyGrantDetailDict,
)
from .override_project_owners_policy_grant_detail import (
    OverrideProjectOwnersPolicyGrantDetail,
    OverrideProjectOwnersPolicyGrantDetailDict,
)
from .use_asset_type_policy_grant_detail import UseAssetTypePolicyGrantDetail, UseAssetTypePolicyGrantDetailDict


class PolicyGrantDetail(SdkBaseModel):
    """Exactly one member is set."""

    create_domain_unit: Optional[CreateDomainUnitPolicyGrantDetail] = Field(default=UNSET, alias="createDomainUnit")
    override_domain_unit_owners: Optional[OverrideDomainUnitOwnersPolicyGrantDetail] = Field(
        default=UNSET, alias="overrideDomainUnitOwners"
    )
    add_to_project_member_pool: Optional[AddToProjectMemberPoolPolicyGrantDetail] = Field(
        default=UNSET, alias="addToProjectMemberPool"
    )
    override_project_owners: Optional[OverrideProjectOwnersPolicyGrantDetail] = Field(
        default=UNSET, alias="overrideProjectOwners"
    )
    create_glossary: Optional[CreateGlossaryPolicyGrantDetail] = Field(default=UNSET, alias="createGlossary")
    create_form_type: Optional[CreateFormTypePolicyGrantDetail] = Field(default=UNSET, alias="createFormType")
    create_asset_type: Optional[CreateAssetTypePolicyGrantDetail] = Field(default=UNSET, alias="createAssetType")
    create_project: Optional[CreateProjectPolicyGrantDetail] = Field(default=UNSET, alias="createProject")
    create_environment_profile: Optional[CreateEnvironmentProfilePolicyGrantDetail] = Field(
        default=UNSET, alias="createEnvironmentProfile"
    )
    delegate_create_environment_profile: Optional[dict[str, Any]] = Field(
        default=UNSET, alias="delegateCreateEnvironmentProfile"
    )
    create_environment: Optional[dict[str, Any]] = Field(default=UNSET, alias="createEnvironment")
    create_environment_from_blueprint: Optional[dict[str, Any]] = Field(
        default=UNSET, alias="createEnvironmentFromBlueprint"
    )
    create_project_from_project_profile: Optional[CreateProjectFromProjectProfilePolicyGrantDetail] = Field(
        default=UNSET, alias="createProjectFromProjectProfile"
    )
    use_asset_type: Optional[UseAssetTypePolicyGrantDetail] = Field(default=UNSET, alias="useAssetType")


class PolicyGrantDetailDict(TypedDict):
    create_domain_unit: NotRequired[CreateDomainUnitPolicyGrantDetailDict]
    override_domain_unit_owners: NotRequired[OverrideDomainUnitOwnersPolicyGrantDetailDict]
    add_to_project_member_pool: NotRequired[AddToProjectMemberPoolPolicyGrantDetailDict]
    override_project_owners: NotRequired[OverrideProjectOwnersPolicyGrantDetailDict]
    create_glossary: NotRequired[CreateGlossaryPolicyGrantDetailDict]
    create_form_type: NotRequired[CreateFormTypePolicyGrantDetailDict]
    create_asset_type: NotRequired[CreateAssetTypePolicyGrantDetailDict]
    create_project: NotRequired[CreateProjectPolicyGrantDetailDict]
    create_environment_profile: NotRequired[CreateEnvironmentProfilePolicyGrantDetailDict]
    delegate_create_environment_profile: NotRequired[dict[str, Any]]
    create_environment: NotRequired[dict[str, Any]]
    create_environment_from_blueprint: NotRequired[dict[str, Any]]
    create_project_from_project_profile: NotRequired[CreateProjectFromProjectProfilePolicyGrantDetailDict]
    use_asset_type: NotRequired[UseAssetTypePolicyGrantDetailDict]
