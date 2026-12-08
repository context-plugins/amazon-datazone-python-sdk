from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .permissions import Permissions, PermissionsDict


class AssetPermission(SdkBaseModel):
    asset_id: str = Field(alias="assetId")
    """The asset ID as part of the asset permissions."""

    permissions: Permissions
    """Exactly one member is set."""


class AssetPermissionDict(TypedDict):
    asset_id: str
    permissions: PermissionsDict
