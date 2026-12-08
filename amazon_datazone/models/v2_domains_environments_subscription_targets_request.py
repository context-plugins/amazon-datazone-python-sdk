from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.subscription_grant_creation_mode import SubscriptionGrantCreationModeOrStr
from .subscription_target_form import SubscriptionTargetForm, SubscriptionTargetFormDict


class V2DomainsEnvironmentsSubscriptionTargetsRequest(SdkBaseModel):
    name: str
    """The name of the subscription target."""

    type_: str = Field(alias="type")
    """The type of the subscription target."""

    subscription_target_config: list[SubscriptionTargetForm] = Field(alias="subscriptionTargetConfig")
    """The configuration of the subscription target."""

    authorized_principals: list[str] = Field(alias="authorizedPrincipals")
    """The authorized principals of the subscription target."""

    manage_access_role: str = Field(alias="manageAccessRole")
    """The manage access role that is used to create the subscription target."""

    applicable_asset_types: list[str] = Field(alias="applicableAssetTypes")
    """The asset types that can be included in the subscription target."""

    provider: Optional[str] = UNSET
    """The provider of the subscription target."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that is provided to ensure the idempotency of the request."""

    subscription_grant_creation_mode: Optional[SubscriptionGrantCreationModeOrStr] = Field(
        default=UNSET, alias="subscriptionGrantCreationMode"
    )
    """Determines the subscription grant creation mode for this target, defining if grants are auto-created upon
    subscription approval or managed manually."""


class V2DomainsEnvironmentsSubscriptionTargetsRequestDict(TypedDict):
    name: str
    type_: str
    subscription_target_config: list[SubscriptionTargetFormDict]
    authorized_principals: list[str]
    manage_access_role: str
    applicable_asset_types: list[str]
    provider: NotRequired[str]
    client_token: NotRequired[str]
    subscription_grant_creation_mode: NotRequired[SubscriptionGrantCreationModeOrStr]
