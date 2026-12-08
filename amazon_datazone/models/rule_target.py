from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_unit_target import DomainUnitTarget, DomainUnitTargetDict


class RuleTarget(SdkBaseModel):
    """Exactly one member is set."""

    domain_unit_target: Optional[DomainUnitTarget] = Field(default=UNSET, alias="domainUnitTarget")


class RuleTargetDict(TypedDict):
    domain_unit_target: NotRequired[DomainUnitTargetDict]
