from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_run_activity import DataSourceRunActivity, DataSourceRunActivityDict


class ListDataSourceRunActivitiesOutput(SdkBaseModel):
    items: list[DataSourceRunActivity]
    """The results of the ListDataSourceRunActivities action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of activities is greater than the default value for the MaxResults parameter, or if you
    explicitly specify a value for MaxResults that is less than the number of activities, the response includes a
    pagination token named NextToken. You can specify this NextToken value in a subsequent call to
    ListDataSourceRunActivities to list the next set of activities."""


class ListDataSourceRunActivitiesOutputDict(TypedDict):
    items: list[DataSourceRunActivityDict]
    next_token: NotRequired[str]
