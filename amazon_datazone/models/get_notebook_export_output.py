from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.file_format import FileFormatOrStr
from .enums.status_inprogress import StatusInprogressOrStr
from .notebook_export_error import NotebookExportError, NotebookExportErrorDict
from .output_location import OutputLocation, OutputLocationDict


class GetNotebookExportOutput(SdkBaseModel):
    id: str
    """The identifier of the notebook export."""

    domain_id: str = Field(alias="domainId")
    """The identifier of the Amazon SageMaker Unified Studio domain."""

    owning_project_id: str = Field(alias="owningProjectId")
    """The identifier of the project that owns the notebook."""

    notebook_id: str = Field(alias="notebookId")
    """The identifier of the notebook."""

    file_format: FileFormatOrStr = Field(alias="fileFormat")
    """The file format of the notebook export."""

    status: StatusInprogressOrStr
    """The status of the notebook export."""

    output_location: Optional[OutputLocation] = Field(default=UNSET, alias="outputLocation")
    """Exactly one member is set."""

    error: Optional[NotebookExportError] = UNSET
    completed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="completedAt")
    """The timestamp of when the notebook export completed."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the notebook export was started."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The identifier of the user who started the notebook export."""


class GetNotebookExportOutputDict(TypedDict):
    id: str
    domain_id: str
    owning_project_id: str
    notebook_id: str
    file_format: FileFormatOrStr
    status: StatusInprogressOrStr
    output_location: NotRequired[OutputLocationDict]
    error: NotRequired[NotebookExportErrorDict]
    completed_at: NotRequired[RFC3339DateTime]
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
