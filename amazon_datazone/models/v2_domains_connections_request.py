from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aws_location import AwsLocation, AwsLocationDict
from .configuration import Configuration, ConfigurationDict
from .connection_properties_input import ConnectionPropertiesInput, ConnectionPropertiesInputDict
from .enums.scope import ScopeOrStr


class V2DomainsConnectionsRequest(SdkBaseModel):
    aws_location: Optional[AwsLocation] = Field(default=UNSET, alias="awsLocation")
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that is provided to ensure the idempotency of the request."""

    configurations: Optional[list[Configuration]] = UNSET
    """The configurations of the connection."""

    description: Optional[str] = UNSET
    """A connection description."""

    environment_identifier: Optional[str] = Field(default=UNSET, alias="environmentIdentifier")
    """The ID of the environment where the connection is created."""

    name: str
    """The connection name."""

    props: Optional[ConnectionPropertiesInput] = UNSET
    """Exactly one member is set."""

    enable_trusted_identity_propagation: Optional[bool] = Field(default=UNSET, alias="enableTrustedIdentityPropagation")
    """Specifies whether the trusted identity propagation is enabled."""

    scope: Optional[ScopeOrStr] = UNSET
    """The scope of the connection."""


class V2DomainsConnectionsRequestDict(TypedDict):
    aws_location: NotRequired[AwsLocationDict]
    client_token: NotRequired[str]
    configurations: NotRequired[list[ConfigurationDict]]
    description: NotRequired[str]
    environment_identifier: NotRequired[str]
    name: str
    props: NotRequired[ConnectionPropertiesInputDict]
    enable_trusted_identity_propagation: NotRequired[bool]
    scope: NotRequired[ScopeOrStr]
