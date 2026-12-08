from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class V2DomainsSubscriptionRequestsRequestUpdateSubscriptionRequest(SdkBaseModel):
    request_reason: str = Field(alias="requestReason")
    """The reason for the UpdateSubscriptionRequest action."""


class V2DomainsSubscriptionRequestsRequestUpdateSubscriptionRequestDict(TypedDict):
    request_reason: str
