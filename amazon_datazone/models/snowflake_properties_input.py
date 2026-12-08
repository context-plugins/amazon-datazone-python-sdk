from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connectivity_properties import ConnectivityProperties, ConnectivityPropertiesDict
from .identity_mapping import IdentityMapping, IdentityMappingDict
from .lineage_sync_input import LineageSyncInput, LineageSyncInputDict


class SnowflakePropertiesInput(SdkBaseModel):
    connectivity_properties: Optional[ConnectivityProperties] = Field(default=UNSET, alias="connectivityProperties")
    snowflake_role: str = Field(alias="snowflakeRole")
    """The Snowflake role used to access Snowflake resources."""

    identity_mapping: IdentityMapping = Field(alias="identityMapping")
    lineage_sync: Optional[LineageSyncInput] = Field(default=UNSET, alias="lineageSync")


class SnowflakePropertiesInputDict(TypedDict):
    connectivity_properties: NotRequired[ConnectivityPropertiesDict]
    snowflake_role: str
    identity_mapping: IdentityMappingDict
    lineage_sync: NotRequired[LineageSyncInputDict]
