from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.job_type_amazon_data_zone_runs_api import JobTypeAmazonDataZoneRunsApiOrStr
from .enums.run_mode_amazon_data_zone_runs_api import RunModeAmazonDataZoneRunsApiOrStr
from .enums.status_job_run_summary import StatusJobRunSummaryOrStr
from .job_run_error import JobRunError, JobRunErrorDict


class JobRunSummary(SdkBaseModel):
    domain_id: Optional[str] = Field(default=UNSET, alias="domainId")
    """The domain ID of the job run."""

    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    """The job ID of a job run."""

    job_type: Optional[JobTypeAmazonDataZoneRunsApiOrStr] = Field(default=UNSET, alias="jobType")
    """The job type of a job run."""

    run_id: Optional[str] = Field(default=UNSET, alias="runId")
    """The run ID of a job run."""

    run_mode: Optional[RunModeAmazonDataZoneRunsApiOrStr] = Field(default=UNSET, alias="runMode")
    """The run mode of a job run."""

    status: Optional[StatusJobRunSummaryOrStr] = UNSET
    """The status of a job run."""

    error: Optional[JobRunError] = UNSET
    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The user who created the job run."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp at which job run was created."""

    start_time: Optional[str] = Field(default=UNSET, alias="startTime")
    """The start time of a job run."""

    end_time: Optional[str] = Field(default=UNSET, alias="endTime")
    """The end time of a job run."""


class JobRunSummaryDict(TypedDict):
    domain_id: NotRequired[str]
    job_id: NotRequired[str]
    job_type: NotRequired[JobTypeAmazonDataZoneRunsApiOrStr]
    run_id: NotRequired[str]
    run_mode: NotRequired[RunModeAmazonDataZoneRunsApiOrStr]
    status: NotRequired[StatusJobRunSummaryOrStr]
    error: NotRequired[JobRunErrorDict]
    created_by: NotRequired[str]
    created_at: NotRequired[str]
    start_time: NotRequired[str]
    end_time: NotRequired[str]
