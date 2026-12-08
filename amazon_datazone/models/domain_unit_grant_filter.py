from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DomainUnitGrantFilter(SdkBaseModel):
    """Exactly one member is set."""

    all_domain_units_grant_filter: Optional[dict[str, Any]] = Field(default=UNSET, alias="allDomainUnitsGrantFilter")


class DomainUnitGrantFilterDict(TypedDict):
    all_domain_units_grant_filter: NotRequired[dict[str, Any]]
