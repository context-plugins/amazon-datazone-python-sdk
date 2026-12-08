from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_variant_iaqrvt import StatusVariantIaqrvtOrStr


class ProjectProfileSummary(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The domain ID of the project profile."""

    id: str
    """The ID of the project profile."""

    name: str
    """The name of a project profile."""

    description: Optional[str] = UNSET
    """The description of the project profile."""

    status: Optional[StatusVariantIaqrvtOrStr] = UNSET
    """The status of a project profile."""

    created_by: str = Field(alias="createdBy")
    """The user who created the project profile."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the project profile was created."""

    last_updated_at: Optional[str] = Field(default=UNSET, alias="lastUpdatedAt")
    """The timestamp at which a project profile was last updated."""

    domain_unit_id: Optional[str] = Field(default=UNSET, alias="domainUnitId")
    """The domain unit ID of the project profile."""


class ProjectProfileSummaryDict(TypedDict):
    domain_id: str
    id: str
    name: str
    description: NotRequired[str]
    status: NotRequired[StatusVariantIaqrvtOrStr]
    created_by: str
    created_at: NotRequired[str]
    last_updated_at: NotRequired[str]
    domain_unit_id: NotRequired[str]
