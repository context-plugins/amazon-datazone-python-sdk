from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V2DomainsDomainUnitsRequest(SdkBaseModel):
    name: str
    """The name of the domain unit."""

    parent_domain_unit_identifier: str = Field(alias="parentDomainUnitIdentifier")
    """The ID of the parent domain unit."""

    description: Optional[str] = UNSET
    """The description of the domain unit."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that is provided to ensure the idempotency of the request."""


class V2DomainsDomainUnitsRequestDict(TypedDict):
    name: str
    parent_domain_unit_identifier: str
    description: NotRequired[str]
    client_token: NotRequired[str]
