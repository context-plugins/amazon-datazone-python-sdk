from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .notebook_run_summary import NotebookRunSummary, NotebookRunSummaryDict


class ListNotebookRunsOutput(SdkBaseModel):
    items: Optional[list[NotebookRunSummary]] = UNSET
    """The results of the ListNotebookRuns action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of notebook runs is greater than the default value for the MaxResults parameter, or if you
    explicitly specify a value for MaxResults that is less than the number of notebook runs, the response includes a
    pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListNotebookRuns to
    list the next set of notebook runs."""


class ListNotebookRunsOutputDict(TypedDict):
    items: NotRequired[list[NotebookRunSummaryDict]]
    next_token: NotRequired[str]
