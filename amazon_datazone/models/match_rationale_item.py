from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .text_match_item import TextMatchItem, TextMatchItemDict


class MatchRationaleItem(SdkBaseModel):
    """Exactly one member is set."""

    text_matches: Optional[list[TextMatchItem]] = Field(default=UNSET, alias="textMatches")
    """A list of TextMatchItems."""


class MatchRationaleItemDict(TypedDict):
    text_matches: NotRequired[list[TextMatchItemDict]]
