from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration import Configuration, ConfigurationDict
from .connection_properties_output import ConnectionPropertiesOutput, ConnectionPropertiesOutputDict
from .enums.scope import ScopeOrStr
from .enums.type import TypeOrStr
from .physical_endpoint import PhysicalEndpoint, PhysicalEndpointDict


class UpdateConnectionOutput(SdkBaseModel):
    configurations: Optional[list[Configuration]] = UNSET
    """The configurations of the connection."""

    connection_id: str = Field(alias="connectionId")
    """The ID of the connection."""

    description: Optional[str] = UNSET
    """The connection description."""

    domain_id: str = Field(alias="domainId")
    """The ID of the domain where a connection is to be updated."""

    domain_unit_id: str = Field(alias="domainUnitId")
    """The ID of the domain unit where a connection is to be updated."""

    environment_id: Optional[str] = Field(default=UNSET, alias="environmentId")
    """The ID of the environment where a connection is to be updated."""

    name: str
    """The name of the connection."""

    physical_endpoints: list[PhysicalEndpoint] = Field(alias="physicalEndpoints")
    """The physical endpoints of the connection."""

    project_id: Optional[str] = Field(default=UNSET, alias="projectId")
    """The project ID of the connection."""

    props: Optional[ConnectionPropertiesOutput] = UNSET
    """Exactly one member is set."""

    type_: TypeOrStr = Field(alias="type")
    """The connection type."""

    scope: Optional[ScopeOrStr] = UNSET
    """The scope of the connection."""


class UpdateConnectionOutputDict(TypedDict):
    configurations: NotRequired[list[ConfigurationDict]]
    connection_id: str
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
