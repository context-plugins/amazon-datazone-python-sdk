from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.project_status_variant_uyysya import ProjectStatusVariantUyysyaOrStr
from .environment_configuration_user_parameter import (
    EnvironmentConfigurationUserParameter,
    EnvironmentConfigurationUserParameterDict,
)
from .environment_deployment_details import EnvironmentDeploymentDetails, EnvironmentDeploymentDetailsDict
from .project_deletion_error import ProjectDeletionError, ProjectDeletionErrorDict
from .resource_tag import ResourceTag, ResourceTagDict


class UpdateProjectOutput(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The identifier of the Amazon DataZone domain in which a project is updated."""

    id: str
    """The identifier of the project that is to be updated."""

    name: str
    """The name of the project that is to be updated."""

    description: Optional[str] = UNSET
    """The description of the project that is to be updated."""

    project_status: Optional[ProjectStatusVariantUyysyaOrStr] = Field(default=UNSET, alias="projectStatus")
    """The status of the project."""

    failure_reasons: Optional[list[ProjectDeletionError]] = Field(default=UNSET, alias="failureReasons")
    """Specifies the error message that is returned if the operation cannot be successfully completed."""

    created_by: str = Field(alias="createdBy")
    """The Amazon DataZone user who created the project."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the project was created."""

    last_updated_at: Optional[str] = Field(default=UNSET, alias="lastUpdatedAt")
    """The timestamp of when the project was last updated."""

    resource_tags: Optional[list[ResourceTag]] = Field(default=UNSET, alias="resourceTags")
    """The resource tags of the project."""

    glossary_terms: Optional[list[str]] = Field(default=UNSET, alias="glossaryTerms")
    """The glossary terms of the project that are to be updated."""

    domain_unit_id: Optional[str] = Field(default=UNSET, alias="domainUnitId")
    """The ID of the domain unit."""

    project_profile_id: Optional[str] = Field(default=UNSET, alias="projectProfileId")
    """The ID of the project profile."""

    user_parameters: Optional[list[EnvironmentConfigurationUserParameter]] = Field(
        default=UNSET, alias="userParameters"
    )
    """The user parameters of the project."""

    environment_deployment_details: Optional[EnvironmentDeploymentDetails] = Field(
        default=UNSET, alias="environmentDeploymentDetails"
    )
    project_category: Optional[str] = Field(default=UNSET, alias="projectCategory")
    """The category of the project."""


class UpdateProjectOutputDict(TypedDict):
    domain_id: str
    id: str
    name: str
    description: NotRequired[str]
    project_status: NotRequired[ProjectStatusVariantUyysyaOrStr]
    failure_reasons: NotRequired[list[ProjectDeletionErrorDict]]
    created_by: str
    created_at: NotRequired[str]
    last_updated_at: NotRequired[str]
    resource_tags: NotRequired[list[ResourceTagDict]]
    glossary_terms: NotRequired[list[str]]
    domain_unit_id: NotRequired[str]
    project_profile_id: NotRequired[str]
    user_parameters: NotRequired[list[EnvironmentConfigurationUserParameterDict]]
    environment_deployment_details: NotRequired[EnvironmentDeploymentDetailsDict]
    project_category: NotRequired[str]
