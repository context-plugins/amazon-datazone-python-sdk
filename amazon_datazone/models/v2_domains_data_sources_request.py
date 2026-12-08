from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_configuration_input import DataSourceConfigurationInput, DataSourceConfigurationInputDict
from .enums.enable_setting import EnableSettingOrStr
from .form_input import FormInput, FormInputDict
from .recommendation_configuration import RecommendationConfiguration, RecommendationConfigurationDict
from .schedule_configuration import ScheduleConfiguration, ScheduleConfigurationDict


class V2DomainsDataSourcesRequest(SdkBaseModel):
    name: str
    """The name of the data source."""

    description: Optional[str] = UNSET
    """The description of the data source."""

    project_identifier: str = Field(alias="projectIdentifier")
    """The identifier of the Amazon DataZone project in which you want to add this data source."""

    environment_identifier: Optional[str] = Field(default=UNSET, alias="environmentIdentifier")
    """The unique identifier of the Amazon DataZone environment to which the data source publishes assets."""

    connection_identifier: Optional[str] = Field(default=UNSET, alias="connectionIdentifier")
    """The ID of the connection."""

    type_: str = Field(alias="type")
    """The type of the data source. In Amazon DataZone, you can use data sources to import technical metadata of assets
    (data) from the source databases or data warehouses into Amazon DataZone. In the current release of Amazon DataZone,
    you can create and run data sources for Amazon Web Services Glue and Amazon Redshift."""

    configuration: Optional[DataSourceConfigurationInput] = UNSET
    """Exactly one member is set."""

    recommendation: Optional[RecommendationConfiguration] = UNSET
    enable_setting: Optional[EnableSettingOrStr] = Field(default=UNSET, alias="enableSetting")
    """Specifies whether the data source is enabled."""

    schedule: Optional[ScheduleConfiguration] = UNSET
    publish_on_import: Optional[bool] = Field(default=UNSET, alias="publishOnImport")
    """Specifies whether the assets that this data source creates in the inventory are to be also automatically
    published to the catalog."""

    asset_forms_input: Optional[list[FormInput]] = Field(default=UNSET, alias="assetFormsInput")
    """The metadata forms that are to be attached to the assets that this data source works with."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that is provided to ensure the idempotency of the request."""


class V2DomainsDataSourcesRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    project_identifier: str
    environment_identifier: NotRequired[str]
    connection_identifier: NotRequired[str]
    type_: str
    configuration: NotRequired[DataSourceConfigurationInputDict]
    recommendation: NotRequired[RecommendationConfigurationDict]
    enable_setting: NotRequired[EnableSettingOrStr]
    schedule: NotRequired[ScheduleConfigurationDict]
    publish_on_import: NotRequired[bool]
    asset_forms_input: NotRequired[list[FormInputDict]]
    client_token: NotRequired[str]
