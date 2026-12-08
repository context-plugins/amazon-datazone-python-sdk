from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AssetRevision(SdkBaseModel):
    domain_id: Optional[str] = Field(default=UNSET, alias="domainId")
    """The Amazon DataZone user who created the inventory asset."""

    id: Optional[str] = UNSET
    """The identifier of the inventory asset revision."""

    revision: Optional[str] = UNSET
    """The revision details of the inventory asset."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The Amazon DataZone user who created the asset revision."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when an inventory asset revison was created."""


class AssetRevisionDict(TypedDict):
    domain_id: NotRequired[str]
    id: NotRequired[str]
    revision: NotRequired[str]
    created_by: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
