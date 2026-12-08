from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.designation_type import DesignationTypeOrStr


class CreateDesignationOutput(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The identifier of the Amazon DataZone domain in which the designation was created."""

    id: str
    """The unique ID of the designation."""

    name: str
    """The name of the designation. The name is unique within the domain."""

    description: Optional[str] = UNSET
    """A human-readable description of the designation and its intended use."""

    designation_type: DesignationTypeOrStr = Field(alias="designationType")
    """The classification of this designation. Valid values: MANAGED — System-defined designations that cannot be
    modified or deleted. USER_CREATED — Designations created through CreateDesignation."""

    policy: str
    """The Cedar permit policy that governs the actions holders of this designation are allowed to perform."""

    deletion_protection: bool = Field(alias="deletionProtection")
    """Specifies whether deletion protection is enabled for this designation. When true, DeleteDesignation is rejected
    until protection is disabled through UpdateDesignation."""

    created_by: str = Field(alias="createdBy")
    """The identifier of the Amazon DataZone user who created the designation."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The date and time when the designation was created."""

    last_updated_at: Optional[str] = Field(default=UNSET, alias="lastUpdatedAt")
    """The date and time when the designation was last updated."""


class CreateDesignationOutputDict(TypedDict):
    domain_id: str
    id: str
    name: str
    description: NotRequired[str]
    designation_type: DesignationTypeOrStr
    policy: str
    deletion_protection: bool
    created_by: str
    created_at: NotRequired[str]
    last_updated_at: NotRequired[str]
