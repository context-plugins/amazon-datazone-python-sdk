from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_configuration_input import DataSourceConfigurationInput, DataSourceConfigurationInputDict
from .enums.enable_setting_variant_iszwqb import EnableSettingVariantIszwqbOrStr
from .form_input import FormInput, FormInputDict
from .recommendation_configuration import RecommendationConfiguration, RecommendationConfigurationDict
from .schedule_configuration import ScheduleConfiguration, ScheduleConfigurationDict


class V2DomainsDataSourcesRequestUpdateDataSource(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name to be updated as part of the UpdateDataSource action."""

    description: Optional[str] = UNSET
    """The description to be updated as part of the UpdateDataSource action."""

    enable_setting: Optional[EnableSettingVariantIszwqbOrStr] = Field(default=UNSET, alias="enableSetting")
    """The enable setting to be updated as part of the UpdateDataSource action."""

    publish_on_import: Optional[bool] = Field(default=UNSET, alias="publishOnImport")
    """The publish on import setting to be updated as part of the UpdateDataSource action."""

    asset_forms_input: Optional[list[FormInput]] = Field(default=UNSET, alias="assetFormsInput")
    """The asset forms to be updated as part of the UpdateDataSource action."""

    schedule: Optional[ScheduleConfiguration] = UNSET
    configuration: Optional[DataSourceConfigurationInput] = UNSET
    """Exactly one member is set."""

    recommendation: Optional[RecommendationConfiguration] = UNSET
    retain_permissions_on_revoke_failure: Optional[bool] = Field(
        default=UNSET, alias="retainPermissionsOnRevokeFailure"
    )
    """Specifies that the granted permissions are retained in case of a self-subscribe functionality failure for a data
    source."""


class V2DomainsDataSourcesRequestUpdateDataSourceDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    enable_setting: NotRequired[EnableSettingVariantIszwqbOrStr]
    publish_on_import: NotRequired[bool]
    asset_forms_input: NotRequired[list[FormInputDict]]
    schedule: NotRequired[ScheduleConfigurationDict]
    configuration: NotRequired[DataSourceConfigurationInputDict]
    recommendation: NotRequired[RecommendationConfigurationDict]
    retain_permissions_on_revoke_failure: NotRequired[bool]
