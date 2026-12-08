from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AcceptedAssetScope(SdkBaseModel):
    asset_id: str = Field(alias="assetId")
    """The asset ID of the accepted asset scope."""

    filter_ids: list[str] = Field(alias="filterIds")
    """The filter IDs of the accepted asset scope."""


class AcceptedAssetScopeDict(TypedDict):
    asset_id: str
    filter_ids: list[str]
