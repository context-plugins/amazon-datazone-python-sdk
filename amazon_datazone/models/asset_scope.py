from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssetScope(SdkBaseModel):
    asset_id: str = Field(alias="assetId")
    """The asset ID of the asset scope."""

    filter_ids: list[str] = Field(alias="filterIds")
    """The filter IDs of the asset scope."""

    status: str
    """The status of the asset scope."""

    scope_name: Optional[str] = Field(default=UNSET, alias="scopeName")
    """The name of the materialized asset scope."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """The error message of the asset scope."""


class AssetScopeDict(TypedDict):
    asset_id: str
    filter_ids: list[str]
    status: str
    scope_name: NotRequired[str]
    error_message: NotRequired[str]
