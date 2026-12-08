from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .match_rationale_item import MatchRationaleItem, MatchRationaleItemDict


class GlossaryTermItemAdditionalAttributes(SdkBaseModel):
    match_rationale: Optional[list[MatchRationaleItem]] = Field(default=UNSET, alias="matchRationale")
    """List of rationales indicating why this item was matched by search."""


class GlossaryTermItemAdditionalAttributesDict(TypedDict):
    match_rationale: NotRequired[list[MatchRationaleItemDict]]
