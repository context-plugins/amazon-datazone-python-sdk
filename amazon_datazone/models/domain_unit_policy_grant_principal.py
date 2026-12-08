from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_unit_grant_filter import DomainUnitGrantFilter, DomainUnitGrantFilterDict


class DomainUnitPolicyGrantPrincipal(SdkBaseModel):
    domain_unit_designation: Literal["OWNER"] = Field(default="OWNER", alias="domainUnitDesignation")
    """Specifes the designation of the domain unit users."""

    domain_unit_identifier: Optional[str] = Field(default=UNSET, alias="domainUnitIdentifier")
    """The ID of the domain unit."""

    domain_unit_grant_filter: Optional[DomainUnitGrantFilter] = Field(default=UNSET, alias="domainUnitGrantFilter")
    """Exactly one member is set."""


class DomainUnitPolicyGrantPrincipalDict(TypedDict):
    domain_unit_designation: Literal["OWNER"]
    domain_unit_identifier: NotRequired[str]
    domain_unit_grant_filter: NotRequired[DomainUnitGrantFilterDict]
