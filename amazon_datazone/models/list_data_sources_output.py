from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_summary import DataSourceSummary, DataSourceSummaryDict


class ListDataSourcesOutput(SdkBaseModel):
    items: list[DataSourceSummary]
    """The results of the ListDataSources action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of data sources is greater than the default value for the MaxResults parameter, or if you
    explicitly specify a value for MaxResults that is less than the number of data sources, the response includes a
    pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListDataSources to
    list the next set of data sources."""


class ListDataSourcesOutputDict(TypedDict):
    items: list[DataSourceSummaryDict]
    next_token: NotRequired[str]
