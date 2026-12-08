from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_data_zone_project_profiles_api import StatusAmazonDataZoneProjectProfilesApiOrStr
from .environment_configuration import EnvironmentConfiguration, EnvironmentConfigurationDict
from .resource_tag_parameter import ResourceTagParameter, ResourceTagParameterDict


class V2DomainsProjectProfilesRequest(SdkBaseModel):
    name: str
    """Project profile name."""

    description: Optional[str] = UNSET
    """A description of a project profile."""

    status: Optional[StatusAmazonDataZoneProjectProfilesApiOrStr] = UNSET
    """Project profile status."""

    project_resource_tags: Optional[list[ResourceTagParameter]] = Field(default=UNSET, alias="projectResourceTags")
    """The resource tags of the project profile."""

    allow_custom_project_resource_tags: Optional[bool] = Field(default=UNSET, alias="allowCustomProjectResourceTags")
    """Specifies whether custom project resource tags are supported."""

    project_resource_tags_description: Optional[str] = Field(default=UNSET, alias="projectResourceTagsDescription")
    """Field viewable through the UI that provides a project user with the allowed resource tag specifications."""

    environment_configurations: Optional[list[EnvironmentConfiguration]] = Field(
        default=UNSET, alias="environmentConfigurations"
    )
    """Environment configurations of the project profile."""

    domain_unit_identifier: Optional[str] = Field(default=UNSET, alias="domainUnitIdentifier")
    """A domain unit ID of the project profile."""


class V2DomainsProjectProfilesRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    status: NotRequired[StatusAmazonDataZoneProjectProfilesApiOrStr]
    project_resource_tags: NotRequired[list[ResourceTagParameterDict]]
    allow_custom_project_resource_tags: NotRequired[bool]
    project_resource_tags_description: NotRequired[str]
    environment_configurations: NotRequired[list[EnvironmentConfigurationDict]]
    domain_unit_identifier: NotRequired[str]
