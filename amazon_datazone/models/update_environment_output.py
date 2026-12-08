from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configurable_environment_action import ConfigurableEnvironmentAction, ConfigurableEnvironmentActionDict
from .custom_parameter import CustomParameter, CustomParameterDict
from .deployment import Deployment, DeploymentDict
from .deployment_properties import DeploymentProperties, DeploymentPropertiesDict
from .enums.status_update_environment_output import StatusUpdateEnvironmentOutputOrStr
from .provisioning_properties import ProvisioningProperties, ProvisioningPropertiesDict
from .resource import Resource, ResourceDict


class UpdateEnvironmentOutput(SdkBaseModel):
    project_id: str = Field(alias="projectId")
    """The project identifier of the environment."""

    id: Optional[str] = UNSET
    """The identifier of the environment that is to be updated."""

    domain_id: str = Field(alias="domainId")
    """The identifier of the domain in which the environment is to be updated."""

    created_by: str = Field(alias="createdBy")
    """The Amazon DataZone user who created the environment."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the environment was created."""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """The timestamp of when the environment was updated."""

    name: str
    """The name to be updated as part of the UpdateEnvironment action."""

    description: Optional[str] = UNSET
    """The description to be updated as part of the UpdateEnvironment action."""

    environment_profile_id: Optional[str] = Field(default=UNSET, alias="environmentProfileId")
    """The profile identifier of the environment."""

    aws_account_id: Optional[str] = Field(default=UNSET, alias="awsAccountId")
    """The identifier of the Amazon Web Services account in which the environment is to be updated."""

    aws_account_region: Optional[str] = Field(default=UNSET, alias="awsAccountRegion")
    """The Amazon Web Services Region in which the environment is updated."""

    provider: str
    """The provider identifier of the environment."""

    provisioned_resources: Optional[list[Resource]] = Field(default=UNSET, alias="provisionedResources")
    """The provisioned resources to be updated as part of the UpdateEnvironment action."""

    status: Optional[StatusUpdateEnvironmentOutputOrStr] = UNSET
    """The status to be updated as part of the UpdateEnvironment action."""

    environment_actions: Optional[list[ConfigurableEnvironmentAction]] = Field(
        default=UNSET, alias="environmentActions"
    )
    """The environment actions to be updated as part of the UpdateEnvironment action."""

    glossary_terms: Optional[list[str]] = Field(default=UNSET, alias="glossaryTerms")
    """The glossary terms to be updated as part of the UpdateEnvironment action."""

    user_parameters: Optional[list[CustomParameter]] = Field(default=UNSET, alias="userParameters")
    """The user parameters to be updated as part of the UpdateEnvironment action."""

    last_deployment: Optional[Deployment] = Field(default=UNSET, alias="lastDeployment")
    provisioning_properties: Optional[ProvisioningProperties] = Field(default=UNSET, alias="provisioningProperties")
    """Exactly one member is set."""

    deployment_properties: Optional[DeploymentProperties] = Field(default=UNSET, alias="deploymentProperties")
    environment_blueprint_id: Optional[str] = Field(default=UNSET, alias="environmentBlueprintId")
    """The blueprint identifier of the environment."""

    environment_configuration_id: Optional[str] = Field(default=UNSET, alias="environmentConfigurationId")
    """The configuration ID of the environment."""

    environment_configuration_name: Optional[str] = Field(default=UNSET, alias="environmentConfigurationName")
    """The configuration name of the environment."""


class UpdateEnvironmentOutputDict(TypedDict):
    project_id: str
    id: NotRequired[str]
    domain_id: str
    created_by: str
    created_at: NotRequired[str]
    updated_at: NotRequired[str]
    name: str
    description: NotRequired[str]
    environment_profile_id: NotRequired[str]
    aws_account_id: NotRequired[str]
    aws_account_region: NotRequired[str]
    provider: str
    provisioned_resources: NotRequired[list[ResourceDict]]
    status: NotRequired[StatusUpdateEnvironmentOutputOrStr]
    environment_actions: NotRequired[list[ConfigurableEnvironmentActionDict]]
    glossary_terms: NotRequired[list[str]]
    user_parameters: NotRequired[list[CustomParameterDict]]
    last_deployment: NotRequired[DeploymentDict]
    provisioning_properties: NotRequired[ProvisioningPropertiesDict]
    deployment_properties: NotRequired[DeploymentPropertiesDict]
    environment_blueprint_id: NotRequired[str]
    environment_configuration_id: NotRequired[str]
    environment_configuration_name: NotRequired[str]
