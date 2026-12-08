from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.selection_mode import SelectionModeOrStr


class AssetTypesForRule(SdkBaseModel):
    selection_mode: SelectionModeOrStr = Field(alias="selectionMode")
    """The selection mode for the rule."""

    specific_asset_types: Optional[list[str]] = Field(default=UNSET, alias="specificAssetTypes")
    """The specific asset types that are included in the rule."""


class AssetTypesForRuleDict(TypedDict):
    selection_mode: SelectionModeOrStr
    specific_asset_types: NotRequired[list[str]]
