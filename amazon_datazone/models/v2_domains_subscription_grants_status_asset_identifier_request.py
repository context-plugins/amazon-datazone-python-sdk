from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_v2_domains_subscription_grants_status_asset_identifier_request import (
    StatusV2DomainsSubscriptionGrantsStatusAssetIdentifierRequestOrStr,
)
from .failure_cause import FailureCause, FailureCauseDict


class V2DomainsSubscriptionGrantsStatusAssetIdentifierRequest(SdkBaseModel):
    status: StatusV2DomainsSubscriptionGrantsStatusAssetIdentifierRequestOrStr
    """The status to be updated as part of the UpdateSubscriptionGrantStatus action."""

    failure_cause: Optional[FailureCause] = Field(default=UNSET, alias="failureCause")
    target_name: Optional[str] = Field(default=UNSET, alias="targetName")
    """The target name to be updated as part of the UpdateSubscriptionGrantStatus action."""


class V2DomainsSubscriptionGrantsStatusAssetIdentifierRequestDict(TypedDict):
    status: StatusV2DomainsSubscriptionGrantsStatusAssetIdentifierRequestOrStr
    failure_cause: NotRequired[FailureCauseDict]
    target_name: NotRequired[str]
