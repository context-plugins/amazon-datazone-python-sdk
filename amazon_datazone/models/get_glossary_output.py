from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_get_glossary_output import StatusGetGlossaryOutputOrStr
from .enums.usage_restriction import UsageRestrictionOrStr


class GetGlossaryOutput(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The ID of the Amazon DataZone domain in which this business glossary exists."""

    id: str
    """The ID of the business glossary."""

    owning_project_id: str = Field(alias="owningProjectId")
    """The ID of the project that owns this business glossary."""

    name: str
    """The name of the business glossary."""

    description: Optional[str] = UNSET
    """The description of the business glossary."""

    status: StatusGetGlossaryOutputOrStr
    """The status of the business glossary."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when this business glossary was created."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The Amazon DataZone user who created this business glossary."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The timestamp of when the business glossary was updated."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The Amazon DataZone user who updated the business glossary."""

    usage_restrictions: Optional[list[UsageRestrictionOrStr]] = Field(default=UNSET, alias="usageRestrictions")
    """The usage restriction of the restricted glossary."""


class GetGlossaryOutputDict(TypedDict):
    domain_id: str
    id: str
    owning_project_id: str
    name: str
    description: NotRequired[str]
    status: StatusGetGlossaryOutputOrStr
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
    usage_restrictions: NotRequired[list[UsageRestrictionOrStr]]
