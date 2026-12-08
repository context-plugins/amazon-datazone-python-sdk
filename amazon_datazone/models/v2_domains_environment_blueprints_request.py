from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_parameter import CustomParameter, CustomParameterDict
from .enums.blueprint_category_v2_domains_environment_blueprints_request import (
    BlueprintCategoryV2DomainsEnvironmentBlueprintsRequestOrStr,
)
from .provisioning_properties import ProvisioningProperties, ProvisioningPropertiesDict


class V2DomainsEnvironmentBlueprintsRequest(SdkBaseModel):
    name: str
    """The name of this Amazon DataZone blueprint."""

    description: Optional[str] = UNSET
    """The description of the Amazon DataZone blueprint."""

    provisioning_properties: ProvisioningProperties = Field(alias="provisioningProperties")
    """Exactly one member is set."""

    user_parameters: Optional[list[CustomParameter]] = Field(default=UNSET, alias="userParameters")
    """The user parameters of this Amazon DataZone blueprint."""

    blueprint_category: Optional[BlueprintCategoryV2DomainsEnvironmentBlueprintsRequestOrStr] = Field(
        default=UNSET, alias="blueprintCategory"
    )
    """The category of the Amazon DataZone blueprint. The only valid value is TOOLING, which creates a blueprint that
    provisions the tooling resources of a project."""


class V2DomainsEnvironmentBlueprintsRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    provisioning_properties: ProvisioningPropertiesDict
    user_parameters: NotRequired[list[CustomParameterDict]]
    blueprint_category: NotRequired[BlueprintCategoryV2DomainsEnvironmentBlueprintsRequestOrStr]
