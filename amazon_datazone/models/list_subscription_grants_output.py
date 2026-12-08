from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .subscription_grant_summary import SubscriptionGrantSummary, SubscriptionGrantSummaryDict


class ListSubscriptionGrantsOutput(SdkBaseModel):
    items: list[SubscriptionGrantSummary]
    """The results of the ListSubscriptionGrants action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of subscription grants is greater than the default value for the MaxResults parameter, or if you
    explicitly specify a value for MaxResults that is less than the number of subscription grants, the response includes
    a pagination token named NextToken. You can specify this NextToken value in a subsequent call to
    ListSubscriptionGrants to list the next set of subscription grants."""


class ListSubscriptionGrantsOutputDict(TypedDict):
    items: list[SubscriptionGrantSummaryDict]
    next_token: NotRequired[str]
