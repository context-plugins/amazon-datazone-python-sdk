from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_reject_subscription_request_output import StatusRejectSubscriptionRequestOutputOrStr
from .metadata_form_summary import MetadataFormSummary, MetadataFormSummaryDict
from .subscribed_listing import SubscribedListing, SubscribedListingDict
from .subscribed_principal import SubscribedPrincipal, SubscribedPrincipalDict


class SubscriptionRequestSummary(SdkBaseModel):
    id: str
    """The identifier of the subscription request."""

    created_by: str = Field(alias="createdBy")
    """The Amazon DataZone user who created the subscription request."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The identifier of the Amazon DataZone user who updated the subscription request."""

    domain_id: str = Field(alias="domainId")
    """The identifier of the Amazon DataZone domain in which a subscription request exists."""

    status: StatusRejectSubscriptionRequestOutputOrStr
    """The status of the subscription request."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp of when a subscription request was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp of when the subscription request was updated."""

    request_reason: str = Field(alias="requestReason")
    """The reason for the subscription request."""

    subscribed_principals: list[SubscribedPrincipal] = Field(alias="subscribedPrincipals")
    """The principals included in the subscription request."""

    subscribed_listings: list[SubscribedListing] = Field(alias="subscribedListings")
    """The listings included in the subscription request."""

    reviewer_id: Optional[str] = Field(default=UNSET, alias="reviewerId")
    """The identifier of the subscription request reviewer."""

    decision_comment: Optional[str] = Field(default=UNSET, alias="decisionComment")
    """The decision comment of the subscription request."""

    existing_subscription_id: Optional[str] = Field(default=UNSET, alias="existingSubscriptionId")
    """The ID of the existing subscription."""

    metadata_forms_summary: Optional[list[MetadataFormSummary]] = Field(default=UNSET, alias="metadataFormsSummary")
    """The summary of the metadata forms."""


class SubscriptionRequestSummaryDict(TypedDict):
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
    metadata_forms_summary: NotRequired[list[MetadataFormSummaryDict]]
