from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .subscription_request_summary import SubscriptionRequestSummary, SubscriptionRequestSummaryDict


class ListSubscriptionRequestsOutput(SdkBaseModel):
    items: list[SubscriptionRequestSummary]
    """The results of the ListSubscriptionRequests action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of subscription requests is greater than the default value for the MaxResults parameter, or if
    you explicitly specify a value for MaxResults that is less than the number of subscription requests, the response
    includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to
    ListSubscriptionRequests to list the next set of subscription requests."""


class ListSubscriptionRequestsOutputDict(TypedDict):
    items: list[SubscriptionRequestSummaryDict]
    next_token: NotRequired[str]
