from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .environment_configuration_user_parameter import (
    EnvironmentConfigurationUserParameter,
    EnvironmentConfigurationUserParameterDict,
)
from .environment_deployment_details import EnvironmentDeploymentDetails, EnvironmentDeploymentDetailsDict


class V2DomainsProjectsRequestUpdateProject(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name to be updated as part of the UpdateProject action."""

    description: Optional[str] = UNSET
    """The description to be updated as part of the UpdateProject action."""

    resource_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="resourceTags")
    """The resource tags of the project."""

    glossary_terms: Optional[list[str]] = Field(default=UNSET, alias="glossaryTerms")
    """The glossary terms to be updated as part of the UpdateProject action."""

    domain_unit_id: Optional[str] = Field(default=UNSET, alias="domainUnitId")
    """The ID of the domain unit."""

    environment_deployment_details: Optional[EnvironmentDeploymentDetails] = Field(
        default=UNSET, alias="environmentDeploymentDetails"
    )
    user_parameters: Optional[list[EnvironmentConfigurationUserParameter]] = Field(
        default=UNSET, alias="userParameters"
    )
    """The user parameters of the project."""

    project_profile_version: Optional[str] = Field(default=UNSET, alias="projectProfileVersion")
    """The project profile version to which the project should be updated. You can only specify the following string for
    this parameter: latest."""


class V2DomainsProjectsRequestUpdateProjectDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    resource_tags: NotRequired[dict[str, str]]
    glossary_terms: NotRequired[list[str]]
    domain_unit_id: NotRequired[str]
    environment_deployment_details: NotRequired[EnvironmentDeploymentDetailsDict]
    user_parameters: NotRequired[list[EnvironmentConfigurationUserParameterDict]]
    project_profile_version: NotRequired[str]
