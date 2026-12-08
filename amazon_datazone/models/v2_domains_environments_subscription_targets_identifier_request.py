from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.subscription_grant_creation_mode import SubscriptionGrantCreationModeOrStr
from .subscription_target_form import SubscriptionTargetForm, SubscriptionTargetFormDict


class V2DomainsEnvironmentsSubscriptionTargetsIdentifierRequest(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name to be updated as part of the UpdateSubscriptionTarget action."""

    authorized_principals: Optional[list[str]] = Field(default=UNSET, alias="authorizedPrincipals")
    """The authorized principals to be updated as part of the UpdateSubscriptionTarget action."""

    applicable_asset_types: Optional[list[str]] = Field(default=UNSET, alias="applicableAssetTypes")
    """The applicable asset types to be updated as part of the UpdateSubscriptionTarget action."""

    subscription_target_config: Optional[list[SubscriptionTargetForm]] = Field(
        default=UNSET, alias="subscriptionTargetConfig"
    )
    """The configuration to be updated as part of the UpdateSubscriptionTarget action."""

    manage_access_role: Optional[str] = Field(default=UNSET, alias="manageAccessRole")
    """The manage access role to be updated as part of the UpdateSubscriptionTarget action."""

    provider: Optional[str] = UNSET
    """The provider to be updated as part of the UpdateSubscriptionTarget action."""

    subscription_grant_creation_mode: Optional[SubscriptionGrantCreationModeOrStr] = Field(
        default=UNSET, alias="subscriptionGrantCreationMode"
    )
    """Determines the subscription grant creation mode for this target, defining if grants are auto-created upon
    subscription approval or managed manually."""


class V2DomainsEnvironmentsSubscriptionTargetsIdentifierRequestDict(TypedDict):
    name: NotRequired[str]
    authorized_principals: NotRequired[list[str]]
    applicable_asset_types: NotRequired[list[str]]
    subscription_target_config: NotRequired[list[SubscriptionTargetFormDict]]
    manage_access_role: NotRequired[str]
    provider: NotRequired[str]
    subscription_grant_creation_mode: NotRequired[SubscriptionGrantCreationModeOrStr]
