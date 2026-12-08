from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .environment_action_summary import EnvironmentActionSummary, EnvironmentActionSummaryDict


class ListEnvironmentActionsOutput(SdkBaseModel):
    items: Optional[list[EnvironmentActionSummary]] = UNSET
    """The results of ListEnvironmentActions."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of environment actions is greater than the default value for the MaxResults parameter, or if you
    explicitly specify a value for MaxResults that is less than the number of environment actions, the response includes
    a pagination token named NextToken. You can specify this NextToken value in a subsequent call to
    ListEnvironmentActions to list the next set of environment actions."""


class ListEnvironmentActionsOutputDict(TypedDict):
    items: NotRequired[list[EnvironmentActionSummaryDict]]
    next_token: NotRequired[str]
