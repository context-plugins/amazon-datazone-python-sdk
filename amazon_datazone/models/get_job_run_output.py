from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.job_type import JobTypeOrStr
from .enums.run_mode import RunModeOrStr
from .enums.status_get_job_run_output import StatusGetJobRunOutputOrStr
from .job_run_details import JobRunDetails, JobRunDetailsDict
from .job_run_error import JobRunError, JobRunErrorDict


class GetJobRunOutput(SdkBaseModel):
    domain_id: Optional[str] = Field(default=UNSET, alias="domainId")
    """The ID of the domain."""

    id: Optional[str] = UNSET
    """The ID of the job run."""

    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    """The ID of the job run."""

    job_type: Optional[JobTypeOrStr] = Field(default=UNSET, alias="jobType")
    """The type of the job run."""

    run_mode: Optional[RunModeOrStr] = Field(default=UNSET, alias="runMode")
    """The mode of the job run."""

    details: Optional[JobRunDetails] = UNSET
    """Exactly one member is set."""

    status: Optional[StatusGetJobRunOutputOrStr] = UNSET
    """The status of the job run."""

    error: Optional[JobRunError] = UNSET
    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The user who created the job run."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the job run was created."""

    start_time: Optional[str] = Field(default=UNSET, alias="startTime")
    """The timestamp of when the job run started."""

    end_time: Optional[str] = Field(default=UNSET, alias="endTime")
    """The timestamp of when the job run ended."""


class GetJobRunOutputDict(TypedDict):
    domain_id: NotRequired[str]
    id: NotRequired[str]
    job_id: NotRequired[str]
    job_type: NotRequired[JobTypeOrStr]
    run_mode: NotRequired[RunModeOrStr]
    details: NotRequired[JobRunDetailsDict]
    status: NotRequired[StatusGetJobRunOutputOrStr]
    error: NotRequired[JobRunErrorDict]
    created_by: NotRequired[str]
    created_at: NotRequired[str]
    start_time: NotRequired[str]
    end_time: NotRequired[str]
