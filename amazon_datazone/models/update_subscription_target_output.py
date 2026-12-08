from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.subscription_grant_creation_mode import SubscriptionGrantCreationModeOrStr
from .subscription_target_form import SubscriptionTargetForm, SubscriptionTargetFormDict


class UpdateSubscriptionTargetOutput(SdkBaseModel):
    id: str
    """Identifier of the subscription target that is to be updated."""

    authorized_principals: list[str] = Field(alias="authorizedPrincipals")
    """The authorized principals to be updated as part of the UpdateSubscriptionTarget action. Updates are supported in
    batches of 5 at a time."""

    domain_id: str = Field(alias="domainId")
    """The identifier of the Amazon DataZone domain in which a subscription target is to be updated."""

    project_id: str = Field(alias="projectId")
    """The identifier of the project in which a subscription target is to be updated."""

    environment_id: str = Field(alias="environmentId")
    """The identifier of the environment in which a subscription target is to be updated."""

    name: str
    """The name to be updated as part of the UpdateSubscriptionTarget action."""

    type_: str = Field(alias="type")
    """The type to be updated as part of the UpdateSubscriptionTarget action."""

    created_by: str = Field(alias="createdBy")
    """The Amazon DataZone user who created the subscription target."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The Amazon DataZone user who updated the subscription target."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp of when a subscription target was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The timestamp of when the subscription target was updated."""

    manage_access_role: Optional[str] = Field(default=UNSET, alias="manageAccessRole")
    """The manage access role to be updated as part of the UpdateSubscriptionTarget action."""

    applicable_asset_types: list[str] = Field(alias="applicableAssetTypes")
    """The applicable asset types to be updated as part of the UpdateSubscriptionTarget action."""

    subscription_target_config: list[SubscriptionTargetForm] = Field(alias="subscriptionTargetConfig")
    """The configuration to be updated as part of the UpdateSubscriptionTarget action."""

    provider: str
    """The provider to be updated as part of the UpdateSubscriptionTarget action."""

    subscription_grant_creation_mode: Optional[SubscriptionGrantCreationModeOrStr] = Field(
        default=UNSET, alias="subscriptionGrantCreationMode"
    )
    """Determines the subscription grant creation mode for this target, defining if grants are auto-created upon
    subscription approval or managed manually."""


class UpdateSubscriptionTargetOutputDict(TypedDict):
    id: str
    authorized_principals: list[str]
    domain_id: str
    project_id: str
    environment_id: str
    name: str
    type_: str
    created_by: str
    updated_by: NotRequired[str]
    created_at: RFC3339DateTime
    updated_at: NotRequired[RFC3339DateTime]
    manage_access_role: NotRequired[str]
    applicable_asset_types: list[str]
    subscription_target_config: list[SubscriptionTargetFormDict]
    provider: str
    subscription_grant_creation_mode: NotRequired[SubscriptionGrantCreationModeOrStr]
