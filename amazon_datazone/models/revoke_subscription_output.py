from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_revoke_subscription_output import StatusRevokeSubscriptionOutputOrStr
from .subscribed_listing import SubscribedListing, SubscribedListingDict
from .subscribed_principal import SubscribedPrincipal, SubscribedPrincipalDict


class RevokeSubscriptionOutput(SdkBaseModel):
    id: str
    """The identifier of the revoked subscription."""

    created_by: str = Field(alias="createdBy")
    """The identifier of the user who revoked the subscription."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The Amazon DataZone user who revoked the subscription."""

    domain_id: str = Field(alias="domainId")
    """The identifier of the Amazon DataZone domain where you want to revoke a subscription."""

    status: StatusRevokeSubscriptionOutputOrStr
    """The status of the revoked subscription."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp of when the subscription was revoked."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp of when the subscription was revoked."""

    subscribed_principal: SubscribedPrincipal = Field(alias="subscribedPrincipal")
    """Exactly one member is set."""

    subscribed_listing: SubscribedListing = Field(alias="subscribedListing")
    subscription_request_id: Optional[str] = Field(default=UNSET, alias="subscriptionRequestId")
    """The identifier of the subscription request for the revoked subscription."""

    retain_permissions: Optional[bool] = Field(default=UNSET, alias="retainPermissions")
    """Specifies whether permissions are retained when the subscription is revoked."""


class RevokeSubscriptionOutputDict(TypedDict):
    id: str
    created_by: str
    updated_by: NotRequired[str]
    domain_id: str
    status: StatusRevokeSubscriptionOutputOrStr
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    subscribed_principal: SubscribedPrincipalDict
    subscribed_listing: SubscribedListingDict
    subscription_request_id: NotRequired[str]
    retain_permissions: NotRequired[bool]
