from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .asset_scope import AssetScope, AssetScopeDict
from .enums.status_subscribed_asset import StatusSubscribedAssetOrStr
from .failure_cause import FailureCause, FailureCauseDict
from .permissions import Permissions, PermissionsDict


class SubscribedAsset(SdkBaseModel):
    asset_id: str = Field(alias="assetId")
    """The identifier of the asset for which the subscription grant is created."""

    asset_revision: str = Field(alias="assetRevision")
    """The revision of the asset for which the subscription grant is created."""

    status: StatusSubscribedAssetOrStr
    """The status of the asset for which the subscription grant is created."""

    target_name: Optional[str] = Field(default=UNSET, alias="targetName")
    """The target name of the asset for which the subscription grant is created."""

    failure_cause: Optional[FailureCause] = Field(default=UNSET, alias="failureCause")
    granted_timestamp: Optional[str] = Field(default=UNSET, alias="grantedTimestamp")
    """The timestamp of when the subscription grant to the asset is created."""

    failure_timestamp: Optional[str] = Field(default=UNSET, alias="failureTimestamp")
    """The failure timestamp included in the details of the asset for which the subscription grant is created."""

    asset_scope: Optional[AssetScope] = Field(default=UNSET, alias="assetScope")
    permissions: Optional[Permissions] = UNSET
    """Exactly one member is set."""


class SubscribedAssetDict(TypedDict):
    asset_id: str
    asset_revision: str
    status: StatusSubscribedAssetOrStr
    target_name: NotRequired[str]
    failure_cause: NotRequired[FailureCauseDict]
    granted_timestamp: NotRequired[str]
    failure_timestamp: NotRequired[str]
    asset_scope: NotRequired[AssetScopeDict]
    permissions: NotRequired[PermissionsDict]
