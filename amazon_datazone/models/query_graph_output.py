from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .result_item import ResultItem, ResultItemDict


class QueryGraphOutput(SdkBaseModel):
    items: Optional[list[ResultItem]] = UNSET
    """The results of the QueryGraph action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of entities is greater than the default value for the MaxResults parameter, or if you explicitly
    specify a value for MaxResults that is less than the number of entities, the response includes a pagination token
    named NextToken. You can specify this NextToken value in a subsequent call to QueryGraph to list the next set of
    entities."""


class QueryGraphOutputDict(TypedDict):
    items: NotRequired[list[ResultItemDict]]
    next_token: NotRequired[str]
