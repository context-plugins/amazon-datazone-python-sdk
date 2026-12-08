from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .redshift_credential_configuration import RedshiftCredentialConfiguration, RedshiftCredentialConfigurationDict
from .redshift_storage import RedshiftStorage, RedshiftStorageDict
from .relational_filter_configuration import RelationalFilterConfiguration, RelationalFilterConfigurationDict


class RedshiftRunConfigurationOutput(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The ID of the Amazon Web Services account included in the configuration details of the Amazon Redshift data
    source."""

    region: Optional[str] = UNSET
    """The Amazon Web Services region included in the configuration details of the Amazon Redshift data source."""

    data_access_role: Optional[str] = Field(default=UNSET, alias="dataAccessRole")
    """The data access role included in the configuration details of the Amazon Redshift data source."""

    relational_filter_configurations: list[RelationalFilterConfiguration] = Field(
        alias="relationalFilterConfigurations"
    )
    """The relational filger configurations included in the configuration details of the Amazon Redshift data source."""

    redshift_credential_configuration: Optional[RedshiftCredentialConfiguration] = Field(
        default=UNSET, alias="redshiftCredentialConfiguration"
    )
    redshift_storage: RedshiftStorage = Field(alias="redshiftStorage")
    """Exactly one member is set."""


class RedshiftRunConfigurationOutputDict(TypedDict):
    account_id: NotRequired[str]
    region: NotRequired[str]
    data_access_role: NotRequired[str]
    relational_filter_configurations: list[RelationalFilterConfigurationDict]
    redshift_credential_configuration: NotRequired[RedshiftCredentialConfigurationDict]
    redshift_storage: RedshiftStorageDict
