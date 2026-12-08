from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_data_zone_notebook_runs_api import StatusAmazonDataZoneNotebookRunsApiOrStr
from .trigger_source import TriggerSource, TriggerSourceDict


class NotebookRunSummary(SdkBaseModel):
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

    trigger_source: Optional[TriggerSource] = Field(default=UNSET, alias="triggerSource")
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


class NotebookRunSummaryDict(TypedDict):
    id: str
    domain_id: str
    owning_project_id: str
    notebook_id: str
    schedule_id: NotRequired[str]
    status: StatusAmazonDataZoneNotebookRunsApiOrStr
    trigger_source: NotRequired[TriggerSourceDict]
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
    started_at: NotRequired[str]
    completed_at: NotRequired[str]
