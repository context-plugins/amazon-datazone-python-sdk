from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .environment_summary import EnvironmentSummary, EnvironmentSummaryDict


class ListEnvironmentsOutput(SdkBaseModel):
    items: list[EnvironmentSummary]
    """The results of the ListEnvironments action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of environments is greater than the default value for the MaxResults parameter, or if you
    explicitly specify a value for MaxResults that is less than the number of environments, the response includes a
    pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListEnvironments to
    list the next set of environments."""


class ListEnvironmentsOutputDict(TypedDict):
    items: list[EnvironmentSummaryDict]
    next_token: NotRequired[str]
