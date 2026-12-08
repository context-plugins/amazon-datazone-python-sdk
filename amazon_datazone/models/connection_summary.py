from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration import Configuration, ConfigurationDict
from .connection_properties_output import ConnectionPropertiesOutput, ConnectionPropertiesOutputDict
from .enums.scope import ScopeOrStr
from .enums.type import TypeOrStr
from .physical_endpoint import PhysicalEndpoint, PhysicalEndpointDict


class ConnectionSummary(SdkBaseModel):
    configurations: Optional[list[Configuration]] = UNSET
    """The configurations of a connection summary."""

    connection_id: str = Field(alias="connectionId")
    """The ID of a connection."""

    domain_id: str = Field(alias="domainId")
    """The domain ID of a connection."""

    domain_unit_id: str = Field(alias="domainUnitId")
    """The domain unit ID of a connection."""

    environment_id: Optional[str] = Field(default=UNSET, alias="environmentId")
    """The environment ID of a connection."""

    name: str
    """The connection name."""

    physical_endpoints: list[PhysicalEndpoint] = Field(alias="physicalEndpoints")
    """The connection physical endpoints."""

    project_id: Optional[str] = Field(default=UNSET, alias="projectId")
    """The connection project ID."""

    props: Optional[ConnectionPropertiesOutput] = UNSET
    """Exactly one member is set."""

    type_: TypeOrStr = Field(alias="type")
    """The connection type."""

    scope: Optional[ScopeOrStr] = UNSET
    """The scope of the connection."""


class ConnectionSummaryDict(TypedDict):
    configurations: NotRequired[list[ConfigurationDict]]
    connection_id: str
    domain_id: str
    domain_unit_id: str
    environment_id: NotRequired[str]
    name: str
    physical_endpoints: list[PhysicalEndpointDict]
    project_id: NotRequired[str]
    props: NotRequired[ConnectionPropertiesOutputDict]
    type_: TypeOrStr
    scope: NotRequired[ScopeOrStr]
