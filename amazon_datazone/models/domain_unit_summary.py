from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DomainUnitSummary(SdkBaseModel):
    name: str
    """The name of the domain unit summary."""

    id: str
    """The ID of the domain unit summary."""


class DomainUnitSummaryDict(TypedDict):
    name: str
    id: str
