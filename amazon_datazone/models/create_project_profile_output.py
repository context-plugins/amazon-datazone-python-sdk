from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_data_zone_project_profiles_api import StatusAmazonDataZoneProjectProfilesApiOrStr
from .environment_configuration import EnvironmentConfiguration, EnvironmentConfigurationDict
from .resource_tag_parameter import ResourceTagParameter, ResourceTagParameterDict


class CreateProjectProfileOutput(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The ID of the domain where a project profile is created."""

    id: str
    """Project profile ID."""

    name: str
    """Project profile name."""

    description: Optional[str] = UNSET
    """A project profile description."""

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
    """Environment configurations of a project profile."""

    created_by: str = Field(alias="createdBy")
    """A user who created a project profile."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """A timestamp at which a project profile is created."""

    last_updated_at: Optional[str] = Field(default=UNSET, alias="lastUpdatedAt")
    """A timestamp when a project profile was last updated."""

    domain_unit_id: Optional[str] = Field(default=UNSET, alias="domainUnitId")
    """The ID of the domain unit where a project profile is created."""


class CreateProjectProfileOutputDict(TypedDict):
    domain_id: str
    id: str
    name: str
    description: NotRequired[str]
    status: NotRequired[StatusAmazonDataZoneProjectProfilesApiOrStr]
    project_resource_tags: NotRequired[list[ResourceTagParameterDict]]
    allow_custom_project_resource_tags: NotRequired[bool]
    project_resource_tags_description: NotRequired[str]
    environment_configurations: NotRequired[list[EnvironmentConfigurationDict]]
    created_by: str
    created_at: NotRequired[str]
    last_updated_at: NotRequired[str]
    domain_unit_id: NotRequired[str]
