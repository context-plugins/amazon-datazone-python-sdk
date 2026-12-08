from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .relational_filter_configuration import RelationalFilterConfiguration, RelationalFilterConfigurationDict


class GlueRunConfigurationOutput(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services account ID included in the configuration details of the Amazon Web Services Glue data
    source."""

    region: Optional[str] = UNSET
    """The Amazon Web Services region included in the configuration details of the Amazon Web Services Glue data
    source."""

    data_access_role: Optional[str] = Field(default=UNSET, alias="dataAccessRole")
    """The data access role included in the configuration details of the Amazon Web Services Glue data source."""

    relational_filter_configurations: list[RelationalFilterConfiguration] = Field(
        alias="relationalFilterConfigurations"
    )
    """The relational filter configurations included in the configuration details of the Amazon Web Services Glue data
    source."""

    auto_import_data_quality_result: Optional[bool] = Field(default=UNSET, alias="autoImportDataQualityResult")
    """Specifies whether to automatically import data quality metrics as part of the data source run."""

    catalog_name: Optional[str] = Field(default=UNSET, alias="catalogName")
    """The catalog name in the Amazon Web Services Glue run configuration."""


class GlueRunConfigurationOutputDict(TypedDict):
    account_id: NotRequired[str]
    region: NotRequired[str]
    data_access_role: NotRequired[str]
    relational_filter_configurations: list[RelationalFilterConfigurationDict]
    auto_import_data_quality_result: NotRequired[bool]
    catalog_name: NotRequired[str]
