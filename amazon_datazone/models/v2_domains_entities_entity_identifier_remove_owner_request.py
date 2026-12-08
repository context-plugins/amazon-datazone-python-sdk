from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .owner_properties import OwnerProperties, OwnerPropertiesDict


class V2DomainsEntitiesEntityIdentifierRemoveOwnerRequest(SdkBaseModel):
    owner: OwnerProperties
    """Exactly one member is set."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that is provided to ensure the idempotency of the request."""


class V2DomainsEntitiesEntityIdentifierRemoveOwnerRequestDict(TypedDict):
    owner: OwnerPropertiesDict
    client_token: NotRequired[str]
