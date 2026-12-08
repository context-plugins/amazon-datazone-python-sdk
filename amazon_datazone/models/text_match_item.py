from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .match_offset import MatchOffset, MatchOffsetDict


class TextMatchItem(SdkBaseModel):
    attribute: Optional[str] = UNSET
    """The name of the attribute."""

    text: Optional[str] = UNSET
    """Snippet of attribute text containing highlighted content."""

    match_offsets: Optional[list[MatchOffset]] = Field(default=UNSET, alias="matchOffsets")
    """List of offsets indicating matching terms in the TextMatchItem text."""


class TextMatchItemDict(TypedDict):
    attribute: NotRequired[str]
    text: NotRequired[str]
    match_offsets: NotRequired[list[MatchOffsetDict]]
