from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_cancel_subscription_output import StatusCancelSubscriptionOutputOrStr
from .subscribed_listing import SubscribedListing, SubscribedListingDict
from .subscribed_principal import SubscribedPrincipal, SubscribedPrincipalDict


class CancelSubscriptionOutput(SdkBaseModel):
    id: str
    """The identifier of the subscription."""

    created_by: str = Field(alias="createdBy")
    """Specifies the Amazon DataZone user who is cancelling the subscription."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The Amazon DataZone user that cancelled the subscription."""

    domain_id: str = Field(alias="domainId")
    """The unique identifier of the Amazon DataZone domain where the subscription is being cancelled."""

    status: StatusCancelSubscriptionOutputOrStr
    """The status of the request to cancel the subscription."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp that specifies when the request to cancel the subscription was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp that specifies when the subscription was cancelled."""

    subscribed_principal: SubscribedPrincipal = Field(alias="subscribedPrincipal")
    """Exactly one member is set."""

    subscribed_listing: SubscribedListing = Field(alias="subscribedListing")
    subscription_request_id: Optional[str] = Field(default=UNSET, alias="subscriptionRequestId")
    """The unique ID of the subscripton request for the subscription that is being cancelled."""

    retain_permissions: Optional[bool] = Field(default=UNSET, alias="retainPermissions")
    """Specifies whether the permissions to the asset are retained after the subscription is cancelled."""


class CancelSubscriptionOutputDict(TypedDict):
    id: str
    created_by: str
    updated_by: NotRequired[str]
    domain_id: str
    status: StatusCancelSubscriptionOutputOrStr
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    subscribed_principal: SubscribedPrincipalDict
    subscribed_listing: SubscribedListingDict
    subscription_request_id: NotRequired[str]
    retain_permissions: NotRequired[bool]
