from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_run_summary import DataSourceRunSummary, DataSourceRunSummaryDict


class ListDataSourceRunsOutput(SdkBaseModel):
    items: list[DataSourceRunSummary]
    """The results of the ListDataSourceRuns action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of runs is greater than the default value for the MaxResults parameter, or if you explicitly
    specify a value for MaxResults that is less than the number of runs, the response includes a pagination token named
    NextToken. You can specify this NextToken value in a subsequent call to ListDataSourceRuns to list the next set of
    runs."""


class ListDataSourceRunsOutputDict(TypedDict):
    items: list[DataSourceRunSummaryDict]
    next_token: NotRequired[str]
