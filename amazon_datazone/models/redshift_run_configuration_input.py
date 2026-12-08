from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .redshift_credential_configuration import RedshiftCredentialConfiguration, RedshiftCredentialConfigurationDict
from .redshift_storage import RedshiftStorage, RedshiftStorageDict
from .relational_filter_configuration import RelationalFilterConfiguration, RelationalFilterConfigurationDict


class RedshiftRunConfigurationInput(SdkBaseModel):
    data_access_role: Optional[str] = Field(default=UNSET, alias="dataAccessRole")
    """The data access role included in the configuration details of the Amazon Redshift data source."""

    relational_filter_configurations: list[RelationalFilterConfiguration] = Field(
        alias="relationalFilterConfigurations"
    )
    """The relational filger configurations included in the configuration details of the Amazon Redshift data source."""

    redshift_credential_configuration: Optional[RedshiftCredentialConfiguration] = Field(
        default=UNSET, alias="redshiftCredentialConfiguration"
    )
    redshift_storage: Optional[RedshiftStorage] = Field(default=UNSET, alias="redshiftStorage")
    """Exactly one member is set."""


class RedshiftRunConfigurationInputDict(TypedDict):
    data_access_role: NotRequired[str]
    relational_filter_configurations: list[RelationalFilterConfigurationDict]
    redshift_credential_configuration: NotRequired[RedshiftCredentialConfigurationDict]
    redshift_storage: NotRequired[RedshiftStorageDict]
