from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_start_notebook_sync_output import StatusStartNotebookSyncOutputOrStr
from .git_metadata import GitMetadata, GitMetadataDict
from .source_location import SourceLocation, SourceLocationDict


class StartNotebookSyncOutput(SdkBaseModel):
    notebook_id: Optional[str] = Field(default=UNSET, alias="notebookId")
    """The identifier of the synced notebook."""

    status: Optional[StatusStartNotebookSyncOutputOrStr] = UNSET
    """The status of the notebook sync."""

    domain_id: Optional[str] = Field(default=UNSET, alias="domainId")
    """The identifier of the Amazon SageMaker Unified Studio domain."""

    owning_project_id: Optional[str] = Field(default=UNSET, alias="owningProjectId")
    """The identifier of the project that owns the synced notebook."""

    source_location: Optional[SourceLocation] = Field(default=UNSET, alias="sourceLocation")
    """Exactly one member is set."""

    git_metadata: Optional[GitMetadata] = Field(default=UNSET, alias="gitMetadata")
    name: Optional[str] = UNSET
    """The name of the synced notebook."""

    description: Optional[str] = UNSET
    """The description of the synced notebook."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the notebook sync was started."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The identifier of the user who started the notebook sync."""


class StartNotebookSyncOutputDict(TypedDict):
    notebook_id: NotRequired[str]
    status: NotRequired[StatusStartNotebookSyncOutputOrStr]
    domain_id: NotRequired[str]
    owning_project_id: NotRequired[str]
    source_location: NotRequired[SourceLocationDict]
    git_metadata: NotRequired[GitMetadataDict]
    name: NotRequired[str]
    description: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
