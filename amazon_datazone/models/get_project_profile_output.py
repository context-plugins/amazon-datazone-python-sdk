from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_variant_iaslyb import StatusVariantIaslybOrStr
from .environment_configuration import EnvironmentConfiguration, EnvironmentConfigurationDict
from .resource_tag_parameter import ResourceTagParameter, ResourceTagParameterDict


class GetProjectProfileOutput(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The ID of the domain of the project profile."""

    id: str
    """The ID of the project profile."""

    name: str
    """The name of the project profile."""

    description: Optional[str] = UNSET
    """The description of the project profile."""

    status: Optional[StatusVariantIaslybOrStr] = UNSET
    """The status of the project profile."""

    project_resource_tags: Optional[list[ResourceTagParameter]] = Field(default=UNSET, alias="projectResourceTags")
    """The resource tags of the project profile."""

    allow_custom_project_resource_tags: Optional[bool] = Field(default=UNSET, alias="allowCustomProjectResourceTags")
    """Specifies whether custom project resource tags are supported."""

    project_resource_tags_description: Optional[str] = Field(default=UNSET, alias="projectResourceTagsDescription")
    """Field viewable through the UI that provides a project user with the allowed resource tag specifications."""

    environment_configurations: Optional[list[EnvironmentConfiguration]] = Field(
        default=UNSET, alias="environmentConfigurations"
    )
    """The environment configurations of the project profile."""

    created_by: str = Field(alias="createdBy")
    """The user who created the project profile."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the project profile was created."""

    last_updated_at: Optional[str] = Field(default=UNSET, alias="lastUpdatedAt")
    """The timestamp of when project profile was last updated."""

    domain_unit_id: Optional[str] = Field(default=UNSET, alias="domainUnitId")
    """The ID of the domain unit of the project profile."""


class GetProjectProfileOutputDict(TypedDict):
    domain_id: str
    id: str
    name: str
    description: NotRequired[str]
    status: NotRequired[StatusVariantIaslybOrStr]
    project_resource_tags: NotRequired[list[ResourceTagParameterDict]]
    allow_custom_project_resource_tags: NotRequired[bool]
    project_resource_tags_description: NotRequired[str]
    environment_configurations: NotRequired[list[EnvironmentConfigurationDict]]
    created_by: str
    created_at: NotRequired[str]
    last_updated_at: NotRequired[str]
    domain_unit_id: NotRequired[str]
