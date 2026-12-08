from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V2DomainsDomainUnitsRequestUpdateDomainUnit(SdkBaseModel):
    description: Optional[str] = UNSET
    """The description of the domain unit that you want to update."""

    name: Optional[str] = UNSET
    """The name of the domain unit that you want to update."""


class V2DomainsDomainUnitsRequestUpdateDomainUnitDict(TypedDict):
    description: NotRequired[str]
    name: NotRequired[str]
