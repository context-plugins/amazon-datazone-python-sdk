from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .accepted_asset_scope import AcceptedAssetScope, AcceptedAssetScopeDict
from .asset_permission import AssetPermission, AssetPermissionDict
from .form_input import FormInput, FormInputDict
from .subscribed_listing_input import SubscribedListingInput, SubscribedListingInputDict
from .subscribed_principal_input import SubscribedPrincipalInput, SubscribedPrincipalInputDict


class V2DomainsSubscriptionRequestsRequest(SdkBaseModel):
    subscribed_principals: list[SubscribedPrincipalInput] = Field(alias="subscribedPrincipals")
    """The Amazon DataZone principals for whom the subscription request is created."""

    subscribed_listings: list[SubscribedListingInput] = Field(alias="subscribedListings")
    """The published asset for which the subscription grant is to be created."""

    request_reason: str = Field(alias="requestReason")
    """The reason for the subscription request."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that is provided to ensure the idempotency of the request."""

    metadata_forms: Optional[list[FormInput]] = Field(default=UNSET, alias="metadataForms")
    """The metadata form included in the subscription request."""

    asset_permissions: Optional[list[AssetPermission]] = Field(default=UNSET, alias="assetPermissions")
    """The asset permissions of the subscription request."""

    asset_scopes: Optional[list[AcceptedAssetScope]] = Field(default=UNSET, alias="assetScopes")
    """The asset scopes of the subscription request."""


class V2DomainsSubscriptionRequestsRequestDict(TypedDict):
    subscribed_principals: list[SubscribedPrincipalInputDict]
    subscribed_listings: list[SubscribedListingInputDict]
    request_reason: str
    client_token: NotRequired[str]
    metadata_forms: NotRequired[list[FormInputDict]]
    asset_permissions: NotRequired[list[AssetPermissionDict]]
    asset_scopes: NotRequired[list[AcceptedAssetScopeDict]]
