from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_source_configuration_output import DataSourceConfigurationOutput, DataSourceConfigurationOutputDict
from .data_source_error_message import DataSourceErrorMessage, DataSourceErrorMessageDict
from .enums.enable_setting_variant_iszwqb import EnableSettingVariantIszwqbOrStr
from .enums.last_run_status_update_data_source_output import LastRunStatusUpdateDataSourceOutputOrStr
from .enums.status_update_data_source_output import StatusUpdateDataSourceOutputOrStr
from .form_output import FormOutput, FormOutputDict
from .recommendation_configuration import RecommendationConfiguration, RecommendationConfigurationDict
from .schedule_configuration import ScheduleConfiguration, ScheduleConfigurationDict
from .self_grant_status_output import SelfGrantStatusOutput, SelfGrantStatusOutputDict


class UpdateDataSourceOutput(SdkBaseModel):
    id: str
    """The identifier of the data source to be updated."""

    status: Optional[StatusUpdateDataSourceOutputOrStr] = UNSET
    """The status to be updated as part of the UpdateDataSource action."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type to be updated as part of the UpdateDataSource action."""

    name: str
    """The name to be updated as part of the UpdateDataSource action."""

    description: Optional[str] = UNSET
    """The description to be updated as part of the UpdateDataSource action."""

    domain_id: str = Field(alias="domainId")
    """The identifier of the Amazon DataZone domain in which a data source is to be updated."""

    project_id: str = Field(alias="projectId")
    """The identifier of the project where data source is to be updated."""

    environment_id: Optional[str] = Field(default=UNSET, alias="environmentId")
    """The identifier of the environment in which a data source is to be updated."""

    connection_id: Optional[str] = Field(default=UNSET, alias="connectionId")
    """The connection ID."""

    configuration: Optional[DataSourceConfigurationOutput] = UNSET
    """Exactly one member is set."""

    recommendation: Optional[RecommendationConfiguration] = UNSET
    enable_setting: Optional[EnableSettingVariantIszwqbOrStr] = Field(default=UNSET, alias="enableSetting")
    """The enable setting to be updated as part of the UpdateDataSource action."""

    publish_on_import: Optional[bool] = Field(default=UNSET, alias="publishOnImport")
    """The publish on import setting to be updated as part of the UpdateDataSource action."""

    asset_forms_output: Optional[list[FormOutput]] = Field(default=UNSET, alias="assetFormsOutput")
    """The asset forms to be updated as part of the UpdateDataSource action."""

    schedule: Optional[ScheduleConfiguration] = UNSET
    last_run_status: Optional[LastRunStatusUpdateDataSourceOutputOrStr] = Field(default=UNSET, alias="lastRunStatus")
    """The last run status of the data source."""

    last_run_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastRunAt")
    """The timestamp of when the data source was last run."""

    last_run_error_message: Optional[DataSourceErrorMessage] = Field(default=UNSET, alias="lastRunErrorMessage")
    error_message: Optional[DataSourceErrorMessage] = Field(default=UNSET, alias="errorMessage")
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the data source was updated."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The timestamp of when the data source was updated."""

    self_grant_status: Optional[SelfGrantStatusOutput] = Field(default=UNSET, alias="selfGrantStatus")
    """Exactly one member is set."""

    retain_permissions_on_revoke_failure: Optional[bool] = Field(
        default=UNSET, alias="retainPermissionsOnRevokeFailure"
    )
    """Specifies that the granted permissions are retained in case of a self-subscribe functionality failure for a data
    source."""


class UpdateDataSourceOutputDict(TypedDict):
    id: str
    status: NotRequired[StatusUpdateDataSourceOutputOrStr]
    type_: NotRequired[str]
    name: str
    description: NotRequired[str]
    domain_id: str
    project_id: str
    environment_id: NotRequired[str]
    connection_id: NotRequired[str]
    configuration: NotRequired[DataSourceConfigurationOutputDict]
    recommendation: NotRequired[RecommendationConfigurationDict]
    enable_setting: NotRequired[EnableSettingVariantIszwqbOrStr]
    publish_on_import: NotRequired[bool]
    asset_forms_output: NotRequired[list[FormOutputDict]]
    schedule: NotRequired[ScheduleConfigurationDict]
    last_run_status: NotRequired[LastRunStatusUpdateDataSourceOutputOrStr]
    last_run_at: NotRequired[RFC3339DateTime]
    last_run_error_message: NotRequired[DataSourceErrorMessageDict]
    error_message: NotRequired[DataSourceErrorMessageDict]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    self_grant_status: NotRequired[SelfGrantStatusOutputDict]
    retain_permissions_on_revoke_failure: NotRequired[bool]
