from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssetInDataProductListingItem(SdkBaseModel):
    entity_id: Optional[str] = Field(default=UNSET, alias="entityId")
    """The entity ID of the listing of the asset in a data product."""

    entity_revision: Optional[str] = Field(default=UNSET, alias="entityRevision")
    """The entity revision of the listing of the asset in a data product."""

    entity_type: Optional[str] = Field(default=UNSET, alias="entityType")
    """The entity type of the listing of the asset in a data product."""


class AssetInDataProductListingItemDict(TypedDict):
    entity_id: NotRequired[str]
    entity_revision: NotRequired[str]
    entity_type: NotRequired[str]
