from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_start_notebook_import_output import StatusStartNotebookImportOutputOrStr
from .enums.type_start_notebook_import_output import TypeStartNotebookImportOutputOrStr
from .source_location import SourceLocation, SourceLocationDict


class StartNotebookImportOutput(SdkBaseModel):
    notebook_id: Optional[str] = Field(default=UNSET, alias="notebookId")
    """The identifier of the imported notebook."""

    status: Optional[StatusStartNotebookImportOutputOrStr] = UNSET
    """The status of the notebook import."""

    domain_id: Optional[str] = Field(default=UNSET, alias="domainId")
    """The identifier of the Amazon SageMaker Unified Studio domain."""

    owning_project_id: Optional[str] = Field(default=UNSET, alias="owningProjectId")
    """The identifier of the project that owns the imported notebook."""

    name: Optional[str] = UNSET
    """The name of the imported notebook."""

    description: Optional[str] = UNSET
    """The description of the imported notebook."""

    type_: Optional[TypeStartNotebookImportOutputOrStr] = Field(default=UNSET, alias="type")
    """The type of the imported notebook."""

    source_location: Optional[SourceLocation] = Field(default=UNSET, alias="sourceLocation")
    """Exactly one member is set."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the notebook import was started."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The identifier of the user who started the notebook import."""


class StartNotebookImportOutputDict(TypedDict):
    notebook_id: NotRequired[str]
    status: NotRequired[StatusStartNotebookImportOutputOrStr]
    domain_id: NotRequired[str]
    owning_project_id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    type_: NotRequired[TypeStartNotebookImportOutputOrStr]
    source_location: NotRequired[SourceLocationDict]
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
