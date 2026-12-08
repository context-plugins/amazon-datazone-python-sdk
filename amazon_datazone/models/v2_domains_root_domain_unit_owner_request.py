from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V2DomainsRootDomainUnitOwnerRequest(SdkBaseModel):
    current_owner: str = Field(alias="currentOwner")
    """The current owner of the root domain unit."""

    new_owner: str = Field(alias="newOwner")
    """The new owner of the root domain unit."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure idempotency of the request. This field is automatically populated
    if not provided."""


class V2DomainsRootDomainUnitOwnerRequestDict(TypedDict):
    current_owner: str
    new_owner: str
    client_token: NotRequired[str]
