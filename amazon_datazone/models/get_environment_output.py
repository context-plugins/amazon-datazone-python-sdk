from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configurable_environment_action import ConfigurableEnvironmentAction, ConfigurableEnvironmentActionDict
from .custom_parameter import CustomParameter, CustomParameterDict
from .deployment import Deployment, DeploymentDict
from .deployment_properties import DeploymentProperties, DeploymentPropertiesDict
from .enums.status_amazon_data_zone_environments_api import StatusAmazonDataZoneEnvironmentsApiOrStr
from .provisioning_properties import ProvisioningProperties, ProvisioningPropertiesDict
from .resource import Resource, ResourceDict


class GetEnvironmentOutput(SdkBaseModel):
    project_id: str = Field(alias="projectId")
    """The ID of the Amazon DataZone project in which this environment is created."""

    id: Optional[str] = UNSET
    """The ID of the environment."""

    domain_id: str = Field(alias="domainId")
    """The ID of the Amazon DataZone domain where the environment exists."""

    created_by: str = Field(alias="createdBy")
    """The Amazon DataZone user who created the environment."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the environment was created."""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """The timestamp of when this environment was updated."""

    name: str
    """The name of the environment."""

    description: Optional[str] = UNSET
    """The description of the environment."""

    environment_profile_id: Optional[str] = Field(default=UNSET, alias="environmentProfileId")
    """The ID of the environment profile with which the environment is created."""

    aws_account_id: Optional[str] = Field(default=UNSET, alias="awsAccountId")
    """The ID of the Amazon Web Services account where the environment exists."""

    aws_account_region: Optional[str] = Field(default=UNSET, alias="awsAccountRegion")
    """The Amazon Web Services region where the environment exists."""

    provider: str
    """The provider of this Amazon DataZone environment."""

    provisioned_resources: Optional[list[Resource]] = Field(default=UNSET, alias="provisionedResources")
    """The provisioned resources of this Amazon DataZone environment."""

    status: Optional[StatusAmazonDataZoneEnvironmentsApiOrStr] = UNSET
    """The status of this Amazon DataZone environment."""

    environment_actions: Optional[list[ConfigurableEnvironmentAction]] = Field(
        default=UNSET, alias="environmentActions"
    )
    """The actions of the environment."""

    glossary_terms: Optional[list[str]] = Field(default=UNSET, alias="glossaryTerms")
    """The business glossary terms that can be used in this environment."""

    user_parameters: Optional[list[CustomParameter]] = Field(default=UNSET, alias="userParameters")
    """The user parameters of this Amazon DataZone environment."""

    last_deployment: Optional[Deployment] = Field(default=UNSET, alias="lastDeployment")
    provisioning_properties: Optional[ProvisioningProperties] = Field(default=UNSET, alias="provisioningProperties")
    """Exactly one member is set."""

    deployment_properties: Optional[DeploymentProperties] = Field(default=UNSET, alias="deploymentProperties")
    environment_blueprint_id: Optional[str] = Field(default=UNSET, alias="environmentBlueprintId")
    """The blueprint with which the environment is created."""

    environment_configuration_id: Optional[str] = Field(default=UNSET, alias="environmentConfigurationId")
    """The configuration ID that is used to create the environment."""

    environment_configuration_name: Optional[str] = Field(default=UNSET, alias="environmentConfigurationName")
    """The configuration name that is used to create the environment."""


class GetEnvironmentOutputDict(TypedDict):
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
    status: NotRequired[StatusAmazonDataZoneEnvironmentsApiOrStr]
    environment_actions: NotRequired[list[ConfigurableEnvironmentActionDict]]
    glossary_terms: NotRequired[list[str]]
    user_parameters: NotRequired[list[CustomParameterDict]]
    last_deployment: NotRequired[DeploymentDict]
    provisioning_properties: NotRequired[ProvisioningPropertiesDict]
    deployment_properties: NotRequired[DeploymentPropertiesDict]
    environment_blueprint_id: NotRequired[str]
    environment_configuration_id: NotRequired[str]
    environment_configuration_name: NotRequired[str]
