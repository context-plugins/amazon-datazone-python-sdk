from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DomainUnitTarget(SdkBaseModel):
    domain_unit_id: str = Field(alias="domainUnitId")
    """The ID of the domain unit."""

    include_child_domain_units: Optional[bool] = Field(default=UNSET, alias="includeChildDomainUnits")
    """Specifies whether to apply a rule to the child domain units."""


class DomainUnitTargetDict(TypedDict):
    domain_unit_id: str
    include_child_domain_units: NotRequired[bool]
