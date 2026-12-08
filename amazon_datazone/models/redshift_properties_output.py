from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_redshift_properties_output import StatusRedshiftPropertiesOutputOrStr
from .redshift_credentials import RedshiftCredentials, RedshiftCredentialsDict
from .redshift_lineage_sync_configuration_output import (
    RedshiftLineageSyncConfigurationOutput,
    RedshiftLineageSyncConfigurationOutputDict,
)
from .redshift_storage_properties import RedshiftStorageProperties, RedshiftStoragePropertiesDict


class RedshiftPropertiesOutput(SdkBaseModel):
    storage: Optional[RedshiftStorageProperties] = UNSET
    """Exactly one member is set."""

    credentials: Optional[RedshiftCredentials] = UNSET
    """Exactly one member is set."""

    is_provisioned_secret: Optional[bool] = Field(default=UNSET, alias="isProvisionedSecret")
    """Specifies whether Amaon Redshift properties has a provisioned secret."""

    jdbc_iam_url: Optional[str] = Field(default=UNSET, alias="jdbcIamUrl")
    """The jdbcIam URL of the Amazon Redshift properties."""

    jdbc_url: Optional[str] = Field(default=UNSET, alias="jdbcUrl")
    """The jdbcURL of the Amazon Redshift properties."""

    redshift_temp_dir: Optional[str] = Field(default=UNSET, alias="redshiftTempDir")
    """The redshiftTempDir of the Amazon Redshift properties."""

    lineage_sync: Optional[RedshiftLineageSyncConfigurationOutput] = Field(default=UNSET, alias="lineageSync")
    status: Optional[StatusRedshiftPropertiesOutputOrStr] = UNSET
    """The status in the Amazon Redshift properties."""

    database_name: Optional[str] = Field(default=UNSET, alias="databaseName")
    """The Amazon Redshift database name."""


class RedshiftPropertiesOutputDict(TypedDict):
    storage: NotRequired[RedshiftStoragePropertiesDict]
    credentials: NotRequired[RedshiftCredentialsDict]
    is_provisioned_secret: NotRequired[bool]
    jdbc_iam_url: NotRequired[str]
    jdbc_url: NotRequired[str]
    redshift_temp_dir: NotRequired[str]
    lineage_sync: NotRequired[RedshiftLineageSyncConfigurationOutputDict]
    status: NotRequired[StatusRedshiftPropertiesOutputOrStr]
    database_name: NotRequired[str]
