from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_parameter import CustomParameter, CustomParameterDict
from .deployment_properties import DeploymentProperties, DeploymentPropertiesDict
from .enums.blueprint_category_get_environment_blueprint_output import (
    BlueprintCategoryGetEnvironmentBlueprintOutputOrStr,
)
from .provisioning_properties import ProvisioningProperties, ProvisioningPropertiesDict


class GetEnvironmentBlueprintOutput(SdkBaseModel):
    id: str
    """The ID of this Amazon DataZone blueprint."""

    name: str
    """The name of this Amazon DataZone blueprint."""

    description: Optional[str] = UNSET
    """The description of this Amazon DataZone blueprint."""

    provider: str
    """The provider of this Amazon DataZone blueprint."""

    provisioning_properties: ProvisioningProperties = Field(alias="provisioningProperties")
    """Exactly one member is set."""

    deployment_properties: Optional[DeploymentProperties] = Field(default=UNSET, alias="deploymentProperties")
    user_parameters: Optional[list[CustomParameter]] = Field(default=UNSET, alias="userParameters")
    """The user parameters of this blueprint."""

    glossary_terms: Optional[list[str]] = Field(default=UNSET, alias="glossaryTerms")
    """The glossary terms attached to this Amazon DataZone blueprint."""

    blueprint_category: Optional[BlueprintCategoryGetEnvironmentBlueprintOutputOrStr] = Field(
        default=UNSET, alias="blueprintCategory"
    )
    """The category of this Amazon DataZone blueprint. The only valid value is TOOLING, which indicates a blueprint that
    provisions the tooling resources of a project."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """A timestamp of when this blueprint was created."""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """The timestamp of when this blueprint was updated."""


class GetEnvironmentBlueprintOutputDict(TypedDict):
    id: str
    name: str
    description: NotRequired[str]
    provider: str
    provisioning_properties: ProvisioningPropertiesDict
    deployment_properties: NotRequired[DeploymentPropertiesDict]
    user_parameters: NotRequired[list[CustomParameterDict]]
    glossary_terms: NotRequired[list[str]]
    blueprint_category: NotRequired[BlueprintCategoryGetEnvironmentBlueprintOutputOrStr]
    created_at: NotRequired[str]
    updated_at: NotRequired[str]
