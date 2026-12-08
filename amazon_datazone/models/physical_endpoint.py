from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aws_location import AwsLocation, AwsLocationDict
from .enums.protocol import ProtocolOrStr
from .glue_connection import GlueConnection, GlueConnectionDict


class PhysicalEndpoint(SdkBaseModel):
    aws_location: Optional[AwsLocation] = Field(default=UNSET, alias="awsLocation")
    glue_connection_name: Optional[str] = Field(default=UNSET, alias="glueConnectionName")
    """The Amazon Web Services Glue connection name."""

    glue_connection_names: Optional[list[str]] = Field(default=UNSET, alias="glueConnectionNames")
    """The Amazon Web Services Glue connection names in the physical endpoint."""

    glue_connection: Optional[GlueConnection] = Field(default=UNSET, alias="glueConnection")
    enable_trusted_identity_propagation: Optional[bool] = Field(default=UNSET, alias="enableTrustedIdentityPropagation")
    """Specified whether trusted identity propagation for the connection is enabled."""

    host: Optional[str] = UNSET
    """The host in the physical endpoints of a connection."""

    port: Optional[int] = UNSET
    """The port in the physical endpoints of a connection."""

    protocol: Optional[ProtocolOrStr] = UNSET
    """The protocol in the physical endpoints of a connection."""

    stage: Optional[str] = UNSET
    """The stage in the physical endpoints of a connection."""


class PhysicalEndpointDict(TypedDict):
    aws_location: NotRequired[AwsLocationDict]
    glue_connection_name: NotRequired[str]
    glue_connection_names: NotRequired[list[str]]
    glue_connection: NotRequired[GlueConnectionDict]
    enable_trusted_identity_propagation: NotRequired[bool]
    host: NotRequired[str]
    port: NotRequired[int]
    protocol: NotRequired[ProtocolOrStr]
    stage: NotRequired[str]
