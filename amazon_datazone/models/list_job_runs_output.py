from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_run_summary import JobRunSummary, JobRunSummaryDict


class ListJobRunsOutput(SdkBaseModel):
    items: Optional[list[JobRunSummary]] = UNSET
    """The results of the ListJobRuns action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of job runs is greater than the default value for the MaxResults parameter, or if you explicitly
    specify a value for MaxResults that is less than the number of job runs, the response includes a pagination token
    named NextToken. You can specify this NextToken value in a subsequent call to ListJobRuns to list the next set of
    job runs."""


class ListJobRunsOutputDict(TypedDict):
    items: NotRequired[list[JobRunSummaryDict]]
    next_token: NotRequired[str]
