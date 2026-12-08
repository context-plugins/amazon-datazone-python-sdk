from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DetailedGlossaryTerm(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of a glossary term attached to the inventory asset."""

    short_description: Optional[str] = Field(default=UNSET, alias="shortDescription")
    """The shoft description of a glossary term attached to the inventory asset."""


class DetailedGlossaryTermDict(TypedDict):
    name: NotRequired[str]
    short_description: NotRequired[str]
