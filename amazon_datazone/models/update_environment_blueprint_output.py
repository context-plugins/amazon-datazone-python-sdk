from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_parameter import CustomParameter, CustomParameterDict
from .deployment_properties import DeploymentProperties, DeploymentPropertiesDict
from .enums.blueprint_category_variant_xnwlot import BlueprintCategoryVariantXnwlotOrStr
from .provisioning_properties import ProvisioningProperties, ProvisioningPropertiesDict


class UpdateEnvironmentBlueprintOutput(SdkBaseModel):
    id: str
    """The identifier of the blueprint to be updated."""

    name: str
    """The name to be updated as part of the UpdateEnvironmentBlueprint action."""

    description: Optional[str] = UNSET
    """The description to be updated as part of the UpdateEnvironmentBlueprint action."""

    provider: str
    """The provider of the blueprint to be udpated."""

    provisioning_properties: ProvisioningProperties = Field(alias="provisioningProperties")
    """Exactly one member is set."""

    deployment_properties: Optional[DeploymentProperties] = Field(default=UNSET, alias="deploymentProperties")
    user_parameters: Optional[list[CustomParameter]] = Field(default=UNSET, alias="userParameters")
    """The user parameters to be updated as part of the UpdateEnvironmentBlueprint action."""

    glossary_terms: Optional[list[str]] = Field(default=UNSET, alias="glossaryTerms")
    """The glossary terms to be updated as part of the UpdateEnvironmentBlueprint action."""

    blueprint_category: Optional[BlueprintCategoryVariantXnwlotOrStr] = Field(default=UNSET, alias="blueprintCategory")
    """The category of the environment blueprint. The only valid value is TOOLING."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the environment blueprint was created."""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """The timestamp of when the blueprint was updated."""


class UpdateEnvironmentBlueprintOutputDict(TypedDict):
    id: str
    name: str
    description: NotRequired[str]
    provider: str
    provisioning_properties: ProvisioningPropertiesDict
    deployment_properties: NotRequired[DeploymentPropertiesDict]
    user_parameters: NotRequired[list[CustomParameterDict]]
    glossary_terms: NotRequired[list[str]]
    blueprint_category: NotRequired[BlueprintCategoryVariantXnwlotOrStr]
    created_at: NotRequired[str]
    updated_at: NotRequired[str]
