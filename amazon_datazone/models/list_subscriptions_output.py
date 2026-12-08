from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .subscription_summary import SubscriptionSummary, SubscriptionSummaryDict


class ListSubscriptionsOutput(SdkBaseModel):
    items: list[SubscriptionSummary]
    """The results of the ListSubscriptions action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of subscriptions is greater than the default value for the MaxResults parameter, or if you
    explicitly specify a value for MaxResults that is less than the number of subscriptions, the response includes a
    pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListSubscriptions to
    list the next set of subscriptions."""


class ListSubscriptionsOutputDict(TypedDict):
    items: list[SubscriptionSummaryDict]
    next_token: NotRequired[str]
