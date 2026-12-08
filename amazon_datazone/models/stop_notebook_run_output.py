from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_stop_notebook_run_output import StatusStopNotebookRunOutputOrStr


class StopNotebookRunOutput(SdkBaseModel):
    id: str
    """The identifier of the notebook run."""

    domain_id: str = Field(alias="domainId")
    """The identifier of the Amazon SageMaker Unified Studio domain."""

    owning_project_id: str = Field(alias="owningProjectId")
    """The identifier of the project that owns the notebook run."""

    status: StatusStopNotebookRunOutputOrStr
    """The status of the notebook run."""


class StopNotebookRunOutputDict(TypedDict):
    id: str
    domain_id: str
    owning_project_id: str
    status: StatusStopNotebookRunOutputOrStr
