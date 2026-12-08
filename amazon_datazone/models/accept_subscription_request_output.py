from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_data_zone_operations_api import StatusAmazonDataZoneOperationsApiOrStr
from .form_output import FormOutput, FormOutputDict
from .subscribed_listing import SubscribedListing, SubscribedListingDict
from .subscribed_principal import SubscribedPrincipal, SubscribedPrincipalDict


class AcceptSubscriptionRequestOutput(SdkBaseModel):
    id: str
    """The identifier of the subscription request."""

    created_by: str = Field(alias="createdBy")
    """Specifies the Amazon DataZone user that accepted the specified subscription request."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """Specifies the Amazon DataZone user who updated the subscription request."""

    domain_id: str = Field(alias="domainId")
    """The unique identifier of the Amazon DataZone domain where the specified subscription request was accepted."""

    status: StatusAmazonDataZoneOperationsApiOrStr
    """Specifies the status of the subscription request."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp that specifies when the subscription request was accepted."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """Specifies the timestamp when subscription request was updated."""

    request_reason: str = Field(alias="requestReason")
    """Specifies the reason for requesting a subscription to the asset."""

    subscribed_principals: list[SubscribedPrincipal] = Field(alias="subscribedPrincipals")
    """Specifies the Amazon DataZone users who are subscribed to the asset specified in the subscription request."""

    subscribed_listings: list[SubscribedListing] = Field(alias="subscribedListings")
    """Specifies the asset for which the subscription request was created."""

    reviewer_id: Optional[str] = Field(default=UNSET, alias="reviewerId")
    """Specifes the ID of the Amazon DataZone user who reviewed the subscription request."""

    decision_comment: Optional[str] = Field(default=UNSET, alias="decisionComment")
    """Specifies the reason for accepting the subscription request."""

    existing_subscription_id: Optional[str] = Field(default=UNSET, alias="existingSubscriptionId")
    """The ID of the existing subscription."""

    metadata_forms: Optional[list[FormOutput]] = Field(default=UNSET, alias="metadataForms")
    """The metadata form in the subscription request."""


class AcceptSubscriptionRequestOutputDict(TypedDict):
    id: str
    created_by: str
    updated_by: NotRequired[str]
    domain_id: str
    status: StatusAmazonDataZoneOperationsApiOrStr
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    request_reason: str
    subscribed_principals: list[SubscribedPrincipalDict]
    subscribed_listings: list[SubscribedListingDict]
    reviewer_id: NotRequired[str]
    decision_comment: NotRequired[str]
    existing_subscription_id: NotRequired[str]
    metadata_forms: NotRequired[list[FormOutputDict]]
