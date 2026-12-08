from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .compute_config import ComputeConfig, ComputeConfigDict
from .network_config import NetworkConfig, NetworkConfigDict
from .notification_config import NotificationConfig, NotificationConfigDict
from .timeout_config import TimeoutConfig, TimeoutConfigDict
from .trigger_source import TriggerSource, TriggerSourceDict


class V2DomainsNotebookRunsRequest(SdkBaseModel):
    owning_project_identifier: str = Field(alias="owningProjectIdentifier")
    """The identifier of the project that owns the notebook run."""

    notebook_identifier: str = Field(alias="notebookIdentifier")
    """The identifier of the notebook to run."""

    schedule_identifier: Optional[str] = Field(default=UNSET, alias="scheduleIdentifier")
    """The identifier of the schedule associated with the notebook run."""

    compute_configuration: Optional[ComputeConfig] = Field(default=UNSET, alias="computeConfiguration")
    network_configuration: Optional[NetworkConfig] = Field(default=UNSET, alias="networkConfiguration")
    timeout_configuration: Optional[TimeoutConfig] = Field(default=UNSET, alias="timeoutConfiguration")
    notification_configuration: Optional[NotificationConfig] = Field(default=UNSET, alias="notificationConfiguration")
    trigger_source: Optional[TriggerSource] = Field(default=UNSET, alias="triggerSource")
    metadata: Optional[dict[str, str]] = UNSET
    """The metadata for the notebook run, specified as key-value pairs. You can specify up to 50 entries, with keys up
    to 128 characters and values up to 1024 characters."""

    parameters: Optional[dict[str, str]] = UNSET
    """The sensitive parameters for the notebook run, specified as key-value pairs. You can specify up to 50 entries,
    with keys up to 128 characters and values up to 1024 characters."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure idempotency of the request. This field is automatically populated
    if not provided."""


class V2DomainsNotebookRunsRequestDict(TypedDict):
    owning_project_identifier: str
    notebook_identifier: str
    schedule_identifier: NotRequired[str]
    compute_configuration: NotRequired[ComputeConfigDict]
    network_configuration: NotRequired[NetworkConfigDict]
    timeout_configuration: NotRequired[TimeoutConfigDict]
    notification_configuration: NotRequired[NotificationConfigDict]
    trigger_source: NotRequired[TriggerSourceDict]
    metadata: NotRequired[dict[str, str]]
    parameters: NotRequired[dict[str, str]]
    client_token: NotRequired[str]
