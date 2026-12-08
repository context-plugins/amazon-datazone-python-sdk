from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_snowflake_properties_output import StatusSnowflakePropertiesOutputOrStr
from .identity_mapping import IdentityMapping, IdentityMappingDict
from .lineage_sync_output import LineageSyncOutput, LineageSyncOutputDict


class SnowflakePropertiesOutput(SdkBaseModel):
    snowflake_role: str = Field(alias="snowflakeRole")
    """The Snowflake role used to access Snowflake resources."""

    identity_mapping: IdentityMapping = Field(alias="identityMapping")
    lineage_sync: LineageSyncOutput = Field(alias="lineageSync")
    status: StatusSnowflakePropertiesOutputOrStr
    """The status of the Snowflake connection."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """An error message returned if the Snowflake connection failed to establish or validate."""


class SnowflakePropertiesOutputDict(TypedDict):
    snowflake_role: str
    identity_mapping: IdentityMappingDict
    lineage_sync: LineageSyncOutputDict
    status: StatusSnowflakePropertiesOutputOrStr
    error_message: NotRequired[str]
