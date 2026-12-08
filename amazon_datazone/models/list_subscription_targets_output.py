from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .subscription_target_summary import SubscriptionTargetSummary, SubscriptionTargetSummaryDict


class ListSubscriptionTargetsOutput(SdkBaseModel):
    items: list[SubscriptionTargetSummary]
    """The results of the ListSubscriptionTargets action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of subscription targets is greater than the default value for the MaxResults parameter, or if you
    explicitly specify a value for MaxResults that is less than the number of subscription targets, the response
    includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to
    ListSubscriptionTargets to list the next set of subscription targets."""


class ListSubscriptionTargetsOutputDict(TypedDict):
    items: list[SubscriptionTargetSummaryDict]
    next_token: NotRequired[str]
