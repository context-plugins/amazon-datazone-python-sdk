from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .environment_configuration_user_parameter import (
    EnvironmentConfigurationUserParameter,
    EnvironmentConfigurationUserParameterDict,
)
from .project_membership_assignment import ProjectMembershipAssignment, ProjectMembershipAssignmentDict


class V2DomainsProjectsRequest(SdkBaseModel):
    name: str
    """The name of the Amazon DataZone project."""

    description: Optional[str] = UNSET
    """The description of the Amazon DataZone project."""

    resource_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="resourceTags")
    """The resource tags of the project."""

    glossary_terms: Optional[list[str]] = Field(default=UNSET, alias="glossaryTerms")
    """The glossary terms that can be used in this Amazon DataZone project."""

    domain_unit_id: Optional[str] = Field(default=UNSET, alias="domainUnitId")
    """The ID of the domain unit. This parameter is not required and if it is not specified, then the project is created
    at the root domain unit level."""

    project_profile_id: Optional[str] = Field(default=UNSET, alias="projectProfileId")
    """The ID of the project profile."""

    user_parameters: Optional[list[EnvironmentConfigurationUserParameter]] = Field(
        default=UNSET, alias="userParameters"
    )
    """The user parameters of the project."""

    project_category: Optional[str] = Field(default=UNSET, alias="projectCategory")
    """The category of the project. Set to 'ADMIN' designates this as an administrative project for the Amazon DataZone
    domain."""

    project_execution_role: Optional[str] = Field(default=UNSET, alias="projectExecutionRole")
    """The default project IAM role that is used to access project resources and run computes such as Glue and
    Sagemaker."""

    membership_assignments: Optional[list[ProjectMembershipAssignment]] = Field(
        default=UNSET, alias="membershipAssignments"
    )
    """The members to be assigned to the project."""


class V2DomainsProjectsRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    resource_tags: NotRequired[dict[str, str]]
    glossary_terms: NotRequired[list[str]]
    domain_unit_id: NotRequired[str]
    project_profile_id: NotRequired[str]
    user_parameters: NotRequired[list[EnvironmentConfigurationUserParameterDict]]
    project_category: NotRequired[str]
    project_execution_role: NotRequired[str]
    membership_assignments: NotRequired[list[ProjectMembershipAssignmentDict]]
