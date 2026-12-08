from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_variant_iaqrvt import StatusVariantIaqrvtOrStr
from .environment_configuration import EnvironmentConfiguration, EnvironmentConfigurationDict
from .resource_tag_parameter import ResourceTagParameter, ResourceTagParameterDict


class V2DomainsProjectProfilesRequestUpdateProjectProfile(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of a project profile."""

    description: Optional[str] = UNSET
    """The description of a project profile."""

    status: Optional[StatusVariantIaqrvtOrStr] = UNSET
    """The status of a project profile."""

    project_resource_tags: Optional[list[ResourceTagParameter]] = Field(default=UNSET, alias="projectResourceTags")
    """The resource tags of the project profile."""

    allow_custom_project_resource_tags: Optional[bool] = Field(default=UNSET, alias="allowCustomProjectResourceTags")
    """Specifies whether custom project resource tags are supported."""

    project_resource_tags_description: Optional[str] = Field(default=UNSET, alias="projectResourceTagsDescription")
    """Field viewable through the UI that provides a project user with the allowed resource tag specifications."""

    environment_configurations: Optional[list[EnvironmentConfiguration]] = Field(
        default=UNSET, alias="environmentConfigurations"
    )
    """The environment configurations of a project profile."""

    domain_unit_identifier: Optional[str] = Field(default=UNSET, alias="domainUnitIdentifier")
    """The ID of the domain unit where a project profile is to be updated."""


class V2DomainsProjectProfilesRequestUpdateProjectProfileDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    status: NotRequired[StatusVariantIaqrvtOrStr]
    project_resource_tags: NotRequired[list[ResourceTagParameterDict]]
    allow_custom_project_resource_tags: NotRequired[bool]
    project_resource_tags_description: NotRequired[str]
    environment_configurations: NotRequired[list[EnvironmentConfigurationDict]]
    domain_unit_identifier: NotRequired[str]
