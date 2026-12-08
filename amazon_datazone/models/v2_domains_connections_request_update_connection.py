from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aws_location import AwsLocation, AwsLocationDict
from .configuration import Configuration, ConfigurationDict
from .connection_properties_patch import ConnectionPropertiesPatch, ConnectionPropertiesPatchDict


class V2DomainsConnectionsRequestUpdateConnection(SdkBaseModel):
    configurations: Optional[list[Configuration]] = UNSET
    """The configurations of the connection."""

    description: Optional[str] = UNSET
    """The description of a connection."""

    aws_location: Optional[AwsLocation] = Field(default=UNSET, alias="awsLocation")
    props: Optional[ConnectionPropertiesPatch] = UNSET
    """Exactly one member is set."""


class V2DomainsConnectionsRequestUpdateConnectionDict(TypedDict):
    configurations: NotRequired[list[ConfigurationDict]]
    description: NotRequired[str]
    aws_location: NotRequired[AwsLocationDict]
    props: NotRequired[ConnectionPropertiesPatchDict]
