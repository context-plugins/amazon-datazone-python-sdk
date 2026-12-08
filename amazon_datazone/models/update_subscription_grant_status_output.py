from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_update_subscription_grant_status_output import StatusUpdateSubscriptionGrantStatusOutputOrStr
from .granted_entity import GrantedEntity, GrantedEntityDict
from .subscribed_asset import SubscribedAsset, SubscribedAssetDict


class UpdateSubscriptionGrantStatusOutput(SdkBaseModel):
    id: str
    """The identifier of the subscription grant."""

    created_by: str = Field(alias="createdBy")
    """The Amazon DataZone domain user who created the subscription grant status."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The Amazon DataZone user who updated the subscription grant status."""

    domain_id: str = Field(alias="domainId")
    """The identifier of the Amazon DataZone domain in which a subscription grant status is to be updated."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp of when the subscription grant status was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp of when the subscription grant status is to be updated."""

    environment_id: Optional[str] = Field(default=UNSET, alias="environmentId")
    """The ID of the environment in which the subscription grant is updated."""

    subscription_target_id: str = Field(alias="subscriptionTargetId")
    """The identifier of the subscription target whose subscription grant status is to be updated."""

    granted_entity: GrantedEntity = Field(alias="grantedEntity")
    """Exactly one member is set."""

    status: StatusUpdateSubscriptionGrantStatusOutputOrStr
    """The status to be updated as part of the UpdateSubscriptionGrantStatus action."""

    assets: Optional[list[SubscribedAsset]] = UNSET
    """The details of the asset for which the subscription grant is created."""

    subscription_id: Optional[str] = Field(default=UNSET, alias="subscriptionId")
    """The identifier of the subscription."""


class UpdateSubscriptionGrantStatusOutputDict(TypedDict):
    id: str
    created_by: str
    updated_by: NotRequired[str]
    domain_id: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    environment_id: NotRequired[str]
    subscription_target_id: str
    granted_entity: GrantedEntityDict
    status: StatusUpdateSubscriptionGrantStatusOutputOrStr
    assets: NotRequired[list[SubscribedAssetDict]]
    subscription_id: NotRequired[str]
