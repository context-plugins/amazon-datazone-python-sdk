from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_source_configuration_output import DataSourceConfigurationOutput, DataSourceConfigurationOutputDict
from .data_source_error_message import DataSourceErrorMessage, DataSourceErrorMessageDict
from .enums.enable_setting_delete_data_source_output import EnableSettingDeleteDataSourceOutputOrStr
from .enums.last_run_status import LastRunStatusOrStr
from .enums.status_delete_data_source_output import StatusDeleteDataSourceOutputOrStr
from .form_output import FormOutput, FormOutputDict
from .schedule_configuration import ScheduleConfiguration, ScheduleConfigurationDict
from .self_grant_status_output import SelfGrantStatusOutput, SelfGrantStatusOutputDict


class DeleteDataSourceOutput(SdkBaseModel):
    id: str
    """The ID of the data source that is deleted."""

    status: Optional[StatusDeleteDataSourceOutputOrStr] = UNSET
    """The status of this data source."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of this data source."""

    name: str
    """The name of the data source that is deleted."""

    description: Optional[str] = UNSET
    """The description of the data source that is deleted."""

    domain_id: str = Field(alias="domainId")
    """The ID of the Amazon DataZone domain in which the data source is deleted."""

    project_id: str = Field(alias="projectId")
    """The ID of the project in which this data source exists and from which it's deleted."""

    environment_id: Optional[str] = Field(default=UNSET, alias="environmentId")
    """The ID of the environemnt associated with this data source."""

    connection_id: Optional[str] = Field(default=UNSET, alias="connectionId")
    """The ID of the connection that is deleted."""

    configuration: Optional[DataSourceConfigurationOutput] = UNSET
    """Exactly one member is set."""

    enable_setting: Optional[EnableSettingDeleteDataSourceOutputOrStr] = Field(default=UNSET, alias="enableSetting")
    """The enable setting of the data source that specifies whether the data source is enabled or disabled."""

    publish_on_import: Optional[bool] = Field(default=UNSET, alias="publishOnImport")
    """Specifies whether the assets that this data source creates in the inventory are to be also automatically
    published to the catalog."""

    asset_forms_output: Optional[list[FormOutput]] = Field(default=UNSET, alias="assetFormsOutput")
    """The asset data forms associated with this data source."""

    schedule: Optional[ScheduleConfiguration] = UNSET
    last_run_status: Optional[LastRunStatusOrStr] = Field(default=UNSET, alias="lastRunStatus")
    """The status of the last run of this data source."""

    last_run_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastRunAt")
    """The timestamp of when the data source was last run."""

    last_run_error_message: Optional[DataSourceErrorMessage] = Field(default=UNSET, alias="lastRunErrorMessage")
    error_message: Optional[DataSourceErrorMessage] = Field(default=UNSET, alias="errorMessage")
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when this data source was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The timestamp of when this data source was updated."""

    self_grant_status: Optional[SelfGrantStatusOutput] = Field(default=UNSET, alias="selfGrantStatus")
    """Exactly one member is set."""

    retain_permissions_on_revoke_failure: Optional[bool] = Field(
        default=UNSET, alias="retainPermissionsOnRevokeFailure"
    )
    """Specifies that the granted permissions are retained in case of a self-subscribe functionality failure for a data
    source."""


class DeleteDataSourceOutputDict(TypedDict):
    id: str
    status: NotRequired[StatusDeleteDataSourceOutputOrStr]
    type_: NotRequired[str]
    name: str
    description: NotRequired[str]
    domain_id: str
    project_id: str
    environment_id: NotRequired[str]
    connection_id: NotRequired[str]
    configuration: NotRequired[DataSourceConfigurationOutputDict]
    enable_setting: NotRequired[EnableSettingDeleteDataSourceOutputOrStr]
    publish_on_import: NotRequired[bool]
    asset_forms_output: NotRequired[list[FormOutputDict]]
    schedule: NotRequired[ScheduleConfigurationDict]
    last_run_status: NotRequired[LastRunStatusOrStr]
    last_run_at: NotRequired[RFC3339DateTime]
    last_run_error_message: NotRequired[DataSourceErrorMessageDict]
    error_message: NotRequired[DataSourceErrorMessageDict]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    self_grant_status: NotRequired[SelfGrantStatusOutputDict]
    retain_permissions_on_revoke_failure: NotRequired[bool]
