from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AssetTargetNameMap(SdkBaseModel):
    asset_id: str = Field(alias="assetId")
    """The identifier of the inventory asset."""

    target_name: str = Field(alias="targetName")
    """The target name in the asset target name map."""


class AssetTargetNameMapDict(TypedDict):
    asset_id: str
    target_name: str
