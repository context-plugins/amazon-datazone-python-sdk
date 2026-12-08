from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .accepted_asset_scope import AcceptedAssetScope, AcceptedAssetScopeDict
from .asset_permission import AssetPermission, AssetPermissionDict


class V2DomainsSubscriptionRequestsAcceptRequest(SdkBaseModel):
    decision_comment: Optional[str] = Field(default=UNSET, alias="decisionComment")
    """A description that specifies the reason for accepting the specified subscription request."""

    asset_scopes: Optional[list[AcceptedAssetScope]] = Field(default=UNSET, alias="assetScopes")
    """The asset scopes of the accept subscription request."""

    asset_permissions: Optional[list[AssetPermission]] = Field(default=UNSET, alias="assetPermissions")
    """The asset permissions of the accept subscription request."""


class V2DomainsSubscriptionRequestsAcceptRequestDict(TypedDict):
    decision_comment: NotRequired[str]
    asset_scopes: NotRequired[list[AcceptedAssetScopeDict]]
    asset_permissions: NotRequired[list[AssetPermissionDict]]
