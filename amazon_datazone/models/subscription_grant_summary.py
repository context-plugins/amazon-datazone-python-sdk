from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_data_zone_subscription_grants_api import StatusAmazonDataZoneSubscriptionGrantsApiOrStr
from .granted_entity import GrantedEntity, GrantedEntityDict
from .subscribed_asset import SubscribedAsset, SubscribedAssetDict


class SubscriptionGrantSummary(SdkBaseModel):
    id: str
    """The identifier of the subscription grant."""

    created_by: str = Field(alias="createdBy")
    """The datazone user who created the subscription grant."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The Amazon DataZone user who updated the subscription grant."""

    domain_id: str = Field(alias="domainId")
    """The identifier of the Amazon DataZone domain in which a subscription grant exists."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp of when a subscription grant was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp of when the subscription grant was updated."""

    environment_id: Optional[str] = Field(default=UNSET, alias="environmentId")
    """The environment ID of the subscription grant."""

    subscription_target_id: str = Field(alias="subscriptionTargetId")
    """The identifier of the target of the subscription grant."""

    granted_entity: GrantedEntity = Field(alias="grantedEntity")
    """Exactly one member is set."""

    status: StatusAmazonDataZoneSubscriptionGrantsApiOrStr
    """The status of the subscription grant."""

    assets: Optional[list[SubscribedAsset]] = UNSET
    """The assets included in the subscription grant."""

    subscription_id: Optional[str] = Field(default=UNSET, alias="subscriptionId")
    """The ID of the subscription."""


class SubscriptionGrantSummaryDict(TypedDict):
    id: str
    created_by: str
    updated_by: NotRequired[str]
    domain_id: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    environment_id: NotRequired[str]
    subscription_target_id: str
    granted_entity: GrantedEntityDict
    status: StatusAmazonDataZoneSubscriptionGrantsApiOrStr
    assets: NotRequired[list[SubscribedAssetDict]]
    subscription_id: NotRequired[str]
