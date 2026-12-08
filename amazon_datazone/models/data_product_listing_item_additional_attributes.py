from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .match_rationale_item import MatchRationaleItem, MatchRationaleItemDict


class DataProductListingItemAdditionalAttributes(SdkBaseModel):
    forms: Optional[str] = UNSET
    """The metadata forms of the asset of the data product."""

    match_rationale: Optional[list[MatchRationaleItem]] = Field(default=UNSET, alias="matchRationale")
    """List of rationales indicating why this item was matched by search."""


class DataProductListingItemAdditionalAttributesDict(TypedDict):
    forms: NotRequired[str]
    match_rationale: NotRequired[list[MatchRationaleItemDict]]
