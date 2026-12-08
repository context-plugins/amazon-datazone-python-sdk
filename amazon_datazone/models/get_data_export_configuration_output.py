from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict
from .enums.status_amazon_data_zone_data_export_configuration_api import (
    StatusAmazonDataZoneDataExportConfigurationApiOrStr,
)


class GetDataExportConfigurationOutput(SdkBaseModel):
    is_export_enabled: Optional[bool] = Field(default=UNSET, alias="isExportEnabled")
    """Specifies whether the export is enabled."""

    status: Optional[StatusAmazonDataZoneDataExportConfigurationApiOrStr] = UNSET
    """The status of the data export configuration."""

    encryption_configuration: Optional[EncryptionConfiguration] = Field(default=UNSET, alias="encryptionConfiguration")
    s3_table_bucket_arn: Optional[str] = Field(default=UNSET, alias="s3TableBucketArn")
    """The Amazon S3 table bucket ARN as part of the data export configuration details."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp at which the data export configuration report was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The timestamp at which the data export configuration report was updated."""


class GetDataExportConfigurationOutputDict(TypedDict):
    is_export_enabled: NotRequired[bool]
    status: NotRequired[StatusAmazonDataZoneDataExportConfigurationApiOrStr]
    encryption_configuration: NotRequired[EncryptionConfigurationDict]
    s3_table_bucket_arn: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
