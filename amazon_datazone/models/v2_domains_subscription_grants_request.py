from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .asset_target_name_map import AssetTargetNameMap, AssetTargetNameMapDict
from .granted_entity_input import GrantedEntityInput, GrantedEntityInputDict


class V2DomainsSubscriptionGrantsRequest(SdkBaseModel):
    environment_identifier: str = Field(alias="environmentIdentifier")
    """The ID of the environment in which the subscription grant is created."""

    subscription_target_identifier: Optional[str] = Field(default=UNSET, alias="subscriptionTargetIdentifier")
    """The ID of the subscription target for which the subscription grant is created."""

    granted_entity: GrantedEntityInput = Field(alias="grantedEntity")
    """Exactly one member is set."""

    asset_target_names: Optional[list[AssetTargetNameMap]] = Field(default=UNSET, alias="assetTargetNames")
    """The names of the assets for which the subscription grant is created."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that is provided to ensure the idempotency of the request."""


class V2DomainsSubscriptionGrantsRequestDict(TypedDict):
    environment_identifier: str
    subscription_target_identifier: NotRequired[str]
    granted_entity: GrantedEntityInputDict
    asset_target_names: NotRequired[list[AssetTargetNameMapDict]]
    client_token: NotRequired[str]
