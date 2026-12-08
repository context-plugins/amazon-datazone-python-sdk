from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PostLineageEventOutput(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the lineage event."""

    domain_id: Optional[str] = Field(default=UNSET, alias="domainId")
    """The ID of the domain."""


class PostLineageEventOutputDict(TypedDict):
    id: NotRequired[str]
    domain_id: NotRequired[str]
