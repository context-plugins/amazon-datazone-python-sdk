from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration import Configuration, ConfigurationDict
from .connection_properties_output import ConnectionPropertiesOutput, ConnectionPropertiesOutputDict
from .enums.scope import ScopeOrStr
from .enums.type import TypeOrStr
from .physical_endpoint import PhysicalEndpoint, PhysicalEndpointDict


class CreateConnectionOutput(SdkBaseModel):
    connection_id: str = Field(alias="connectionId")
    """The ID of the connection."""

    configurations: Optional[list[Configuration]] = UNSET
    """The configurations of the connection."""

    description: Optional[str] = UNSET
    """The connection description."""

    domain_id: str = Field(alias="domainId")
    """The ID of the domain where the connection is created."""

    domain_unit_id: str = Field(alias="domainUnitId")
    """The ID of the domain unit where the connection is created."""

    environment_id: Optional[str] = Field(default=UNSET, alias="environmentId")
    """The ID of the environment where the connection is created."""

    name: str
    """The connection name."""

    physical_endpoints: list[PhysicalEndpoint] = Field(alias="physicalEndpoints")
    """The physical endpoints of the connection."""

    project_id: Optional[str] = Field(default=UNSET, alias="projectId")
    """The ID of the project where the connection is created."""

    props: Optional[ConnectionPropertiesOutput] = UNSET
    """Exactly one member is set."""

    type_: TypeOrStr = Field(alias="type")
    """The connection type."""

    scope: Optional[ScopeOrStr] = UNSET
    """The scope of the connection."""


class CreateConnectionOutputDict(TypedDict):
    connection_id: str
    configurations: NotRequired[list[ConfigurationDict]]
    description: NotRequired[str]
    domain_id: str
    domain_unit_id: str
    environment_id: NotRequired[str]
    name: str
    physical_endpoints: list[PhysicalEndpointDict]
    project_id: NotRequired[str]
    props: NotRequired[ConnectionPropertiesOutputDict]
    type_: TypeOrStr
    scope: NotRequired[ScopeOrStr]
