from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration import Configuration, ConfigurationDict
from .connection_credentials import ConnectionCredentials, ConnectionCredentialsDict
from .connection_properties_output import ConnectionPropertiesOutput, ConnectionPropertiesOutputDict
from .enums.scope import ScopeOrStr
from .enums.type_get_connection_output import TypeGetConnectionOutputOrStr
from .physical_endpoint import PhysicalEndpoint, PhysicalEndpointDict


class GetConnectionOutput(SdkBaseModel):
    connection_credentials: Optional[ConnectionCredentials] = Field(default=UNSET, alias="connectionCredentials")
    configurations: Optional[list[Configuration]] = UNSET
    """The configurations of the connection."""

    connection_id: str = Field(alias="connectionId")
    """The ID of the connection."""

    description: Optional[str] = UNSET
    """Connection description."""

    domain_id: str = Field(alias="domainId")
    """The domain ID of the connection."""

    domain_unit_id: str = Field(alias="domainUnitId")
    """The domain unit ID of the connection."""

    environment_id: Optional[str] = Field(default=UNSET, alias="environmentId")
    """The ID of the environment."""

    environment_user_role: Optional[str] = Field(default=UNSET, alias="environmentUserRole")
    """The environment user role."""

    name: str
    """The name of the connection."""

    physical_endpoints: list[PhysicalEndpoint] = Field(alias="physicalEndpoints")
    """The physical endpoints of the connection."""

    project_id: Optional[str] = Field(default=UNSET, alias="projectId")
    """The ID of the project."""

    props: Optional[ConnectionPropertiesOutput] = UNSET
    """Exactly one member is set."""

    type_: TypeGetConnectionOutputOrStr = Field(alias="type")
    """The type of the connection."""

    scope: Optional[ScopeOrStr] = UNSET
    """The scope of the connection."""


class GetConnectionOutputDict(TypedDict):
    connection_credentials: NotRequired[ConnectionCredentialsDict]
    configurations: NotRequired[list[ConfigurationDict]]
    connection_id: str
    description: NotRequired[str]
    domain_id: str
    domain_unit_id: str
    environment_id: NotRequired[str]
    environment_user_role: NotRequired[str]
    name: str
    physical_endpoints: list[PhysicalEndpointDict]
    project_id: NotRequired[str]
    props: NotRequired[ConnectionPropertiesOutputDict]
    type_: TypeGetConnectionOutputOrStr
    scope: NotRequired[ScopeOrStr]
