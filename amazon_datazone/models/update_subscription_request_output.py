from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_reject_subscription_request_output import StatusRejectSubscriptionRequestOutputOrStr
from .form_output import FormOutput, FormOutputDict
from .subscribed_listing import SubscribedListing, SubscribedListingDict
from .subscribed_principal import SubscribedPrincipal, SubscribedPrincipalDict


class UpdateSubscriptionRequestOutput(SdkBaseModel):
    id: str
    """The identifier of the subscription request that is to be updated."""

    created_by: str = Field(alias="createdBy")
    """The Amazon DataZone user who created the subscription request."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The Amazon DataZone user who updated the subscription request."""

    domain_id: str = Field(alias="domainId")
    """The identifier of the Amazon DataZone domain in which a subscription request is to be updated."""

    status: StatusRejectSubscriptionRequestOutputOrStr
    """The status of the subscription request."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp of when the subscription request was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp of when the subscription request was updated."""

    request_reason: str = Field(alias="requestReason")
    """The reason for the UpdateSubscriptionRequest action."""

    subscribed_principals: list[SubscribedPrincipal] = Field(alias="subscribedPrincipals")
    """The subscribed principals of the subscription request."""

    subscribed_listings: list[SubscribedListing] = Field(alias="subscribedListings")
    """The subscribed listings of the subscription request."""

    reviewer_id: Optional[str] = Field(default=UNSET, alias="reviewerId")
    """The identifier of the Amazon DataZone user who reviews the subscription request."""

    decision_comment: Optional[str] = Field(default=UNSET, alias="decisionComment")
    """The decision comment of the UpdateSubscriptionRequest action."""

    existing_subscription_id: Optional[str] = Field(default=UNSET, alias="existingSubscriptionId")
    """The ID of the existing subscription."""

    metadata_forms: Optional[list[FormOutput]] = Field(default=UNSET, alias="metadataForms")
    """Metadata forms included in the subscription request."""


class UpdateSubscriptionRequestOutputDict(TypedDict):
    id: str
    created_by: str
    updated_by: NotRequired[str]
    domain_id: str
    status: StatusRejectSubscriptionRequestOutputOrStr
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    request_reason: str
    subscribed_principals: list[SubscribedPrincipalDict]
    subscribed_listings: list[SubscribedListingDict]
    reviewer_id: NotRequired[str]
    decision_comment: NotRequired[str]
    existing_subscription_id: NotRequired[str]
    metadata_forms: NotRequired[list[FormOutputDict]]
