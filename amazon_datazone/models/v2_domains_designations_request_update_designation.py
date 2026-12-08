from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V2DomainsDesignationsRequestUpdateDesignation(SdkBaseModel):
    name: Optional[str] = UNSET
    """The updated name of the designation. The name must be unique within the domain."""

    description: Optional[str] = UNSET
    """The updated human-readable description of the designation and its intended use."""

    policy: Optional[str] = UNSET
    """The updated Cedar permit policy. Omit to keep the existing policy."""

    deletion_protection: Optional[bool] = Field(default=UNSET, alias="deletionProtection")
    """Specifies whether deletion protection is enabled for this designation. Omit to keep the existing value."""


class V2DomainsDesignationsRequestUpdateDesignationDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    policy: NotRequired[str]
    deletion_protection: NotRequired[bool]
