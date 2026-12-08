from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict


class V2DomainsDataExportConfigurationRequest(SdkBaseModel):
    enable_export: bool = Field(alias="enableExport")
    """Specifies that the export is to be enabled as part of creating data export configuration details."""

    encryption_configuration: Optional[EncryptionConfiguration] = Field(default=UNSET, alias="encryptionConfiguration")
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure idempotency of the request. This field is automatically populated
    if not provided."""


class V2DomainsDataExportConfigurationRequestDict(TypedDict):
    enable_export: bool
    encryption_configuration: NotRequired[EncryptionConfigurationDict]
    client_token: NotRequired[str]
