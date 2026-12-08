from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.blueprint_category_variant_xnwlot import BlueprintCategoryVariantXnwlotOrStr
from .provisioning_properties import ProvisioningProperties, ProvisioningPropertiesDict


class EnvironmentBlueprintSummary(SdkBaseModel):
    id: str
    """The identifier of the blueprint."""

    name: str
    """The name of the blueprint."""

    description: Optional[str] = UNSET
    """The description of a blueprint."""

    provider: str
    """The provider of the blueprint."""

    provisioning_properties: ProvisioningProperties = Field(alias="provisioningProperties")
    """Exactly one member is set."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when an environment blueprint was created."""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """The timestamp of when the blueprint was enabled."""

    blueprint_category: Optional[BlueprintCategoryVariantXnwlotOrStr] = Field(default=UNSET, alias="blueprintCategory")
    """The category of the environment blueprint. The only valid value is TOOLING."""


class EnvironmentBlueprintSummaryDict(TypedDict):
    id: str
    name: str
    description: NotRequired[str]
    provider: str
    provisioning_properties: ProvisioningPropertiesDict
    created_at: NotRequired[str]
    updated_at: NotRequired[str]
    blueprint_category: NotRequired[BlueprintCategoryVariantXnwlotOrStr]
