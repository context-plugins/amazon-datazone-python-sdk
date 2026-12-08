from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_pool_summary import AccountPoolSummary, AccountPoolSummaryDict


class ListAccountPoolsOutput(SdkBaseModel):
    items: Optional[list[AccountPoolSummary]] = UNSET
    """The results of the ListAccountPools operation."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of account pools is greater than the default value for the MaxResults parameter, or if you
    explicitly specify a value for MaxResults that is less than the number of account pools, the response includes a
    pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListAccountPools to
    list the next set of account pools."""


class ListAccountPoolsOutputDict(TypedDict):
    items: NotRequired[list[AccountPoolSummaryDict]]
    next_token: NotRequired[str]
