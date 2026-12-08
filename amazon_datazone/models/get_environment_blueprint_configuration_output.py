from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .provisioning_configuration import ProvisioningConfiguration, ProvisioningConfigurationDict
from .resource_configuration import ResourceConfiguration, ResourceConfigurationDict


class GetEnvironmentBlueprintConfigurationOutput(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The ID of the Amazon DataZone domain where this blueprint exists."""

    environment_blueprint_id: str = Field(alias="environmentBlueprintId")
    """The ID of the blueprint."""

    provisioning_role_arn: Optional[str] = Field(default=UNSET, alias="provisioningRoleArn")
    """The ARN of the provisioning role with which this blueprint is created."""

    environment_role_permission_boundary: Optional[str] = Field(
        default=UNSET, alias="environmentRolePermissionBoundary"
    )
    """The environment role permissions boundary."""

    manage_access_role_arn: Optional[str] = Field(default=UNSET, alias="manageAccessRoleArn")
    """The ARN of the manage access role with which this blueprint is created."""

    enabled_regions: Optional[list[str]] = Field(default=UNSET, alias="enabledRegions")
    """The Amazon Web Services regions in which this blueprint is enabled."""

    regional_parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="regionalParameters")
    """The regional parameters of the blueprint."""

    allow_user_provided_configurations: Optional[bool] = Field(default=UNSET, alias="allowUserProvidedConfigurations")
    """Specifies whether user-provided resource configurations are allowed for the environment blueprint."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when this blueprint was created."""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """The timestamp of when this blueprint was upated."""

    resource_configurations: Optional[list[ResourceConfiguration]] = Field(
        default=UNSET, alias="resourceConfigurations"
    )
    """The resource configurations of the environment blueprint."""

    provisioning_configurations: Optional[list[ProvisioningConfiguration]] = Field(
        default=UNSET, alias="provisioningConfigurations"
    )
    """The provisioning configuration of a blueprint."""


class GetEnvironmentBlueprintConfigurationOutputDict(TypedDict):
    domain_id: str
    environment_blueprint_id: str
    provisioning_role_arn: NotRequired[str]
    environment_role_permission_boundary: NotRequired[str]
    manage_access_role_arn: NotRequired[str]
    enabled_regions: NotRequired[list[str]]
    regional_parameters: NotRequired[dict[str, str]]
    allow_user_provided_configurations: NotRequired[bool]
    created_at: NotRequired[str]
    updated_at: NotRequired[str]
    resource_configurations: NotRequired[list[ResourceConfigurationDict]]
    provisioning_configurations: NotRequired[list[ProvisioningConfigurationDict]]
