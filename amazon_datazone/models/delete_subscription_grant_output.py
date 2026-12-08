from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_delete_subscription_grant_output import StatusDeleteSubscriptionGrantOutputOrStr
from .granted_entity import GrantedEntity, GrantedEntityDict
from .subscribed_asset import SubscribedAsset, SubscribedAssetDict


class DeleteSubscriptionGrantOutput(SdkBaseModel):
    id: str
    """The ID of the subscription grant that is deleted."""

    created_by: str = Field(alias="createdBy")
    """The Amazon DataZone user who created the subscription grant that is deleted."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The Amazon DataZone user who updated the subscription grant that is deleted."""

    domain_id: str = Field(alias="domainId")
    """The ID of the Amazon DataZone domain in which the subscription grant is deleted."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp of when the subscription grant that is deleted was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp of when the subscription grant that is deleted was updated."""

    environment_id: Optional[str] = Field(default=UNSET, alias="environmentId")
    """The ID of the environment in which the subscription grant is deleted."""

    subscription_target_id: str = Field(alias="subscriptionTargetId")
    """The ID of the subscription target associated with the subscription grant that is deleted."""

    granted_entity: GrantedEntity = Field(alias="grantedEntity")
    """Exactly one member is set."""

    status: StatusDeleteSubscriptionGrantOutputOrStr
    """The status of the subscription grant that is deleted."""

    assets: Optional[list[SubscribedAsset]] = UNSET
    """The assets for which the subsctiption grant that is deleted gave access."""

    subscription_id: Optional[str] = Field(default=UNSET, alias="subscriptionId")
    """The identifier of the subsctiption whose subscription grant is to be deleted."""


class DeleteSubscriptionGrantOutputDict(TypedDict):
    id: str
    created_by: str
    updated_by: NotRequired[str]
    domain_id: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    environment_id: NotRequired[str]
    subscription_target_id: str
    granted_entity: GrantedEntityDict
    status: StatusDeleteSubscriptionGrantOutputOrStr
    assets: NotRequired[list[SubscribedAssetDict]]
    subscription_id: NotRequired[str]
