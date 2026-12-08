from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .provisioning_configuration import ProvisioningConfiguration, ProvisioningConfigurationDict
from .put_resource_configuration import PutResourceConfiguration, PutResourceConfigurationDict


class V2DomainsEnvironmentBlueprintConfigurationsRequest(SdkBaseModel):
    provisioning_role_arn: Optional[str] = Field(default=UNSET, alias="provisioningRoleArn")
    """The ARN of the provisioning role."""

    manage_access_role_arn: Optional[str] = Field(default=UNSET, alias="manageAccessRoleArn")
    """The ARN of the manage access role."""

    environment_role_permission_boundary: Optional[str] = Field(
        default=UNSET, alias="environmentRolePermissionBoundary"
    )
    """The environment role permissions boundary."""

    enabled_regions: list[str] = Field(alias="enabledRegions")
    """Specifies the enabled Amazon Web Services Regions."""

    regional_parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="regionalParameters")
    """The regional parameters in the environment blueprint."""

    resource_configurations: Optional[list[PutResourceConfiguration]] = Field(
        default=UNSET, alias="resourceConfigurations"
    )
    """The resource configurations of the environment blueprint."""

    allow_user_provided_configurations: Optional[bool] = Field(default=UNSET, alias="allowUserProvidedConfigurations")
    """Specifies whether user-provided resource configurations are allowed for the environment blueprint."""

    global_parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="globalParameters")
    """Region-agnostic environment blueprint parameters."""

    provisioning_configurations: Optional[list[ProvisioningConfiguration]] = Field(
        default=UNSET, alias="provisioningConfigurations"
    )
    """The provisioning configuration of a blueprint."""


class V2DomainsEnvironmentBlueprintConfigurationsRequestDict(TypedDict):
    provisioning_role_arn: NotRequired[str]
    manage_access_role_arn: NotRequired[str]
    environment_role_permission_boundary: NotRequired[str]
    enabled_regions: list[str]
    regional_parameters: NotRequired[dict[str, str]]
    resource_configurations: NotRequired[list[PutResourceConfigurationDict]]
    allow_user_provided_configurations: NotRequired[bool]
    global_parameters: NotRequired[dict[str, str]]
    provisioning_configurations: NotRequired[list[ProvisioningConfigurationDict]]
