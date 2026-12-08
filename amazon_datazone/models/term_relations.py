from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TermRelations(SdkBaseModel):
    is_a: Optional[list[str]] = Field(default=UNSET, alias="isA")
    """The isA property of the term relations."""

    classifies: Optional[list[str]] = UNSET
    """The classifies of the term relations."""


class TermRelationsDict(TypedDict):
    is_a: NotRequired[list[str]]
    classifies: NotRequired[list[str]]
