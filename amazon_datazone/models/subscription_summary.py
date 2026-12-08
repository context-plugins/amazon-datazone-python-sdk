from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_approved import StatusApprovedOrStr
from .subscribed_listing import SubscribedListing, SubscribedListingDict
from .subscribed_principal import SubscribedPrincipal, SubscribedPrincipalDict


class SubscriptionSummary(SdkBaseModel):
    id: str
    """The identifier of the subscription."""

    created_by: str = Field(alias="createdBy")
    """The Amazon DataZone user who created the subscription."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The Amazon DataZone user who updated the subscription."""

    domain_id: str = Field(alias="domainId")
    """The identifier of the Amazon DataZone domain in which a subscription exists."""

    status: StatusApprovedOrStr
    """The status of the subscription."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp of when the subscription was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp of when the subscription was updated."""

    subscribed_principal: SubscribedPrincipal = Field(alias="subscribedPrincipal")
    """Exactly one member is set."""

    subscribed_listing: SubscribedListing = Field(alias="subscribedListing")
    subscription_request_id: Optional[str] = Field(default=UNSET, alias="subscriptionRequestId")
    """The identifier of the subscription request for the subscription."""

    retain_permissions: Optional[bool] = Field(default=UNSET, alias="retainPermissions")
    """The retain permissions included in the subscription."""


class SubscriptionSummaryDict(TypedDict):
    id: str
    created_by: str
    updated_by: NotRequired[str]
    domain_id: str
    status: StatusApprovedOrStr
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    subscribed_principal: SubscribedPrincipalDict
    subscribed_listing: SubscribedListingDict
    subscription_request_id: NotRequired[str]
    retain_permissions: NotRequired[bool]
