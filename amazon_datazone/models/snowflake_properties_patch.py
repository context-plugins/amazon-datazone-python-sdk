from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connectivity_properties_patch import ConnectivityPropertiesPatch, ConnectivityPropertiesPatchDict
from .lineage_sync_input import LineageSyncInput, LineageSyncInputDict


class SnowflakePropertiesPatch(SdkBaseModel):
    connectivity_properties_patch: Optional[ConnectivityPropertiesPatch] = Field(
        default=UNSET, alias="connectivityPropertiesPatch"
    )
    snowflake_role: Optional[str] = Field(default=UNSET, alias="snowflakeRole")
    """The Snowflake role used to access Snowflake resources."""

    lineage_sync: Optional[LineageSyncInput] = Field(default=UNSET, alias="lineageSync")


class SnowflakePropertiesPatchDict(TypedDict):
    connectivity_properties_patch: NotRequired[ConnectivityPropertiesPatchDict]
    snowflake_role: NotRequired[str]
    lineage_sync: NotRequired[LineageSyncInputDict]
