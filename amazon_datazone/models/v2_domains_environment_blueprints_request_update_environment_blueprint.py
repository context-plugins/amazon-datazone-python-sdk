from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_parameter import CustomParameter, CustomParameterDict
from .enums.blueprint_category_v2_domains_environment_blueprints_request_update_environment_blueprint import (
    BlueprintCategoryV2DomainsEnvironmentBlueprintsRequestUpdateEnvironmentBlueprintOrStr,
)
from .provisioning_properties import ProvisioningProperties, ProvisioningPropertiesDict


class V2DomainsEnvironmentBlueprintsRequestUpdateEnvironmentBlueprint(SdkBaseModel):
    description: Optional[str] = UNSET
    """The description to be updated as part of the UpdateEnvironmentBlueprint action."""

    provisioning_properties: Optional[ProvisioningProperties] = Field(default=UNSET, alias="provisioningProperties")
    """Exactly one member is set."""

    user_parameters: Optional[list[CustomParameter]] = Field(default=UNSET, alias="userParameters")
    """The user parameters to be updated as part of the UpdateEnvironmentBlueprint action."""

    blueprint_category: Optional[
        BlueprintCategoryV2DomainsEnvironmentBlueprintsRequestUpdateEnvironmentBlueprintOrStr
    ] = Field(default=UNSET, alias="blueprintCategory")
    """The category to update. The only valid value is TOOLING."""


class V2DomainsEnvironmentBlueprintsRequestUpdateEnvironmentBlueprintDict(TypedDict):
    description: NotRequired[str]
    provisioning_properties: NotRequired[ProvisioningPropertiesDict]
    user_parameters: NotRequired[list[CustomParameterDict]]
    blueprint_category: NotRequired[
        BlueprintCategoryV2DomainsEnvironmentBlueprintsRequestUpdateEnvironmentBlueprintOrStr
    ]
