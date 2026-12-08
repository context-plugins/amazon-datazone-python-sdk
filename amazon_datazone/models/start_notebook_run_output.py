from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .compute_config import ComputeConfig, ComputeConfigDict
from .enums.status_amazon_data_zone_notebook_runs_api import StatusAmazonDataZoneNotebookRunsApiOrStr
from .environment_config import EnvironmentConfig, EnvironmentConfigDict
from .network_config import NetworkConfig, NetworkConfigDict
from .notebook_run_error import NotebookRunError, NotebookRunErrorDict
from .notification_config import NotificationConfig, NotificationConfigDict
from .storage_config import StorageConfig, StorageConfigDict
from .timeout_config import TimeoutConfig, TimeoutConfigDict
from .trigger_source import TriggerSource, TriggerSourceDict


class StartNotebookRunOutput(SdkBaseModel):
    id: str
    """The identifier of the notebook run."""

    domain_id: str = Field(alias="domainId")
    """The identifier of the Amazon SageMaker Unified Studio domain."""

    owning_project_id: str = Field(alias="owningProjectId")
    """The identifier of the project that owns the notebook run."""

    notebook_id: str = Field(alias="notebookId")
    """The identifier of the notebook."""

    schedule_id: Optional[str] = Field(default=UNSET, alias="scheduleId")
    """The identifier of the schedule associated with the notebook run."""

    status: StatusAmazonDataZoneNotebookRunsApiOrStr
    """The status of the notebook run."""

    cell_order: Optional[list[dict[str, Any]]] = Field(default=UNSET, alias="cellOrder")
    """The ordered list of cells in the notebook run."""

    metadata: Optional[dict[str, str]] = UNSET
    """The metadata of the notebook run."""

    parameters: Optional[dict[str, str]] = UNSET
    """The sensitive parameters of the notebook run."""

    compute_configuration: Optional[ComputeConfig] = Field(default=UNSET, alias="computeConfiguration")
    network_configuration: Optional[NetworkConfig] = Field(default=UNSET, alias="networkConfiguration")
    timeout_configuration: Optional[TimeoutConfig] = Field(default=UNSET, alias="timeoutConfiguration")
    environment_configuration: Optional[EnvironmentConfig] = Field(default=UNSET, alias="environmentConfiguration")
    storage_configuration: Optional[StorageConfig] = Field(default=UNSET, alias="storageConfiguration")
    notification_configuration: Optional[NotificationConfig] = Field(default=UNSET, alias="notificationConfiguration")
    trigger_source: Optional[TriggerSource] = Field(default=UNSET, alias="triggerSource")
    error: Optional[NotebookRunError] = UNSET
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the notebook run was created."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The identifier of the user who created the notebook run."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The timestamp of when the notebook run was last updated."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The identifier of the user who last updated the notebook run."""

    started_at: Optional[str] = Field(default=UNSET, alias="startedAt")
    """The timestamp of when the notebook run started executing."""

    completed_at: Optional[str] = Field(default=UNSET, alias="completedAt")
    """The timestamp of when the notebook run completed."""


class StartNotebookRunOutputDict(TypedDict):
    id: str
    domain_id: str
    owning_project_id: str
    notebook_id: str
    schedule_id: NotRequired[str]
    status: StatusAmazonDataZoneNotebookRunsApiOrStr
    cell_order: NotRequired[list[dict[str, Any]]]
    metadata: NotRequired[dict[str, str]]
    parameters: NotRequired[dict[str, str]]
    compute_configuration: NotRequired[ComputeConfigDict]
    network_configuration: NotRequired[NetworkConfigDict]
    timeout_configuration: NotRequired[TimeoutConfigDict]
    environment_configuration: NotRequired[EnvironmentConfigDict]
    storage_configuration: NotRequired[StorageConfigDict]
    notification_configuration: NotRequired[NotificationConfigDict]
    trigger_source: NotRequired[TriggerSourceDict]
    error: NotRequired[NotebookRunErrorDict]
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
    started_at: NotRequired[str]
    completed_at: NotRequired[str]
