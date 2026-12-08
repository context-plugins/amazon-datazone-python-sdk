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


class RedshiftPropertiesPatch(SdkBaseModel):
    storage: Optional[RedshiftStorageProperties] = UNSET
    """Exactly one member is set."""

    database_name: Optional[str] = Field(default=UNSET, alias="databaseName")
    """The name in the Amazon Redshift properties patch."""

    host: Optional[str] = UNSET
    """The host in the Amazon Redshift properties patch."""

    port: Optional[int] = UNSET
    """The port in the Amazon Redshift properties patch."""

    credentials: Optional[RedshiftCredentials] = UNSET
    """Exactly one member is set."""

    lineage_sync: Optional[RedshiftLineageSyncConfigurationInput] = Field(default=UNSET, alias="lineageSync")


class RedshiftPropertiesPatchDict(TypedDict):
    storage: NotRequired[RedshiftStoragePropertiesDict]
    database_name: NotRequired[str]
    host: NotRequired[str]
    port: NotRequired[int]
    credentials: NotRequired[RedshiftCredentialsDict]
    lineage_sync: NotRequired[RedshiftLineageSyncConfigurationInputDict]
