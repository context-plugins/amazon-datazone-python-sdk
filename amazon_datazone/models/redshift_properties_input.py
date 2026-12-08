from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .redshift_credentials import RedshiftCredentials, RedshiftCredentialsDict
from .redshift_lineage_sync_configuration_input import (
    RedshiftLineageSyncConfigurationInput,
    RedshiftLineageSyncConfigurationInputDict,
)
from .redshift_storage_properties import RedshiftStorageProperties, RedshiftStoragePropertiesDict


class RedshiftPropertiesInput(SdkBaseModel):
    storage: Optional[RedshiftStorageProperties] = UNSET
    """Exactly one member is set."""

    database_name: Optional[str] = Field(default=UNSET, alias="databaseName")
    """The Amazon Redshift database name."""

    host: Optional[str] = UNSET
    """The Amazon Redshift host."""

    port: Optional[int] = UNSET
    """The Amaon Redshift port."""

    credentials: Optional[RedshiftCredentials] = UNSET
    """Exactly one member is set."""

    lineage_sync: Optional[RedshiftLineageSyncConfigurationInput] = Field(default=UNSET, alias="lineageSync")


class RedshiftPropertiesInputDict(TypedDict):
    storage: NotRequired[RedshiftStoragePropertiesDict]
    database_name: NotRequired[str]
    host: NotRequired[str]
    port: NotRequired[int]
    credentials: NotRequired[RedshiftCredentialsDict]
    lineage_sync: NotRequired[RedshiftLineageSyncConfigurationInputDict]
