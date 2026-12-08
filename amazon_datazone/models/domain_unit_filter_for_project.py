from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DomainUnitFilterForProject(SdkBaseModel):
    domain_unit: str = Field(alias="domainUnit")
    """The domain unit ID to use in the filter."""

    include_child_domain_units: Optional[bool] = Field(default=UNSET, alias="includeChildDomainUnits")
    """Specifies whether to include child domain units."""


class DomainUnitFilterForProjectDict(TypedDict):
    domain_unit: str
    include_child_domain_units: NotRequired[bool]
