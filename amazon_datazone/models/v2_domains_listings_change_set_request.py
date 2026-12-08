from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action import ActionOrStr
from .enums.entity_type import EntityTypeOrStr


class V2DomainsListingsChangeSetRequest(SdkBaseModel):
    entity_identifier: str = Field(alias="entityIdentifier")
    """The ID of the asset."""

    entity_type: EntityTypeOrStr = Field(alias="entityType")
    """The type of an entity."""

    entity_revision: Optional[str] = Field(default=UNSET, alias="entityRevision")
    """The revision of an asset."""

    action: ActionOrStr
    """Specifies whether to publish or unpublish a listing."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that is provided to ensure the idempotency of the request."""


class V2DomainsListingsChangeSetRequestDict(TypedDict):
    entity_identifier: str
    entity_type: EntityTypeOrStr
    entity_revision: NotRequired[str]
    action: ActionOrStr
    client_token: NotRequired[str]
