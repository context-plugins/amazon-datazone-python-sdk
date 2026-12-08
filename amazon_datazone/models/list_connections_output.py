from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection_summary import ConnectionSummary, ConnectionSummaryDict


class ListConnectionsOutput(SdkBaseModel):
    items: list[ConnectionSummary]
    """The results of the ListConnections action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of connections is greater than the default value for the MaxResults parameter, or if you
    explicitly specify a value for MaxResults that is less than the number of connections, the response includes a
    pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListConnections to
    list the next set of connections."""


class ListConnectionsOutputDict(TypedDict):
    items: list[ConnectionSummaryDict]
    next_token: NotRequired[str]
