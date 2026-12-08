from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V2DomainsDesignationsRequest(SdkBaseModel):
    name: str
    """The name of the designation. The name must be unique within the domain."""

    description: Optional[str] = UNSET
    """A human-readable description of the designation and its intended use."""

    policy: str
    """The Cedar permit policy that defines the actions holders of this designation are allowed to perform."""

    deletion_protection: Optional[bool] = Field(default=UNSET, alias="deletionProtection")
    """Specifies whether deletion protection is enabled for this designation. Defaults to true when omitted. When
    enabled, DeleteDesignation is rejected until protection is disabled through UpdateDesignation."""


class V2DomainsDesignationsRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    policy: str
    deletion_protection: NotRequired[bool]
