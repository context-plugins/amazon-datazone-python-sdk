from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MatchOffset(SdkBaseModel):
    start_offset: Optional[int] = Field(default=UNSET, alias="startOffset")
    """The 0-indexed number indicating the start position (inclusive) of a matched term."""

    end_offset: Optional[int] = Field(default=UNSET, alias="endOffset")
    """The 0-indexed number indicating the end position (exclusive) of a matched term."""


class MatchOffsetDict(TypedDict):
    start_offset: NotRequired[int]
    end_offset: NotRequired[int]
