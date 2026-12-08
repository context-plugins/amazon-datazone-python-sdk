from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V2DomainsSubscriptionRequestsRejectRequest(SdkBaseModel):
    decision_comment: Optional[str] = Field(default=UNSET, alias="decisionComment")
    """The decision comment of the rejected subscription request."""


class V2DomainsSubscriptionRequestsRejectRequestDict(TypedDict):
    decision_comment: NotRequired[str]
