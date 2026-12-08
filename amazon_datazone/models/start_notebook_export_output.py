from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.file_format import FileFormatOrStr
from .enums.status_inprogress import StatusInprogressOrStr


class StartNotebookExportOutput(SdkBaseModel):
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

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the notebook export was started."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The identifier of the user who started the notebook export."""


class StartNotebookExportOutputDict(TypedDict):
    id: str
    domain_id: str
    owning_project_id: str
    notebook_id: str
    file_format: FileFormatOrStr
    status: StatusInprogressOrStr
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
