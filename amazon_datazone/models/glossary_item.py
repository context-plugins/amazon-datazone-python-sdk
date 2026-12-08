from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_glossary_item import StatusGlossaryItemOrStr
from .enums.usage_restriction import UsageRestrictionOrStr
from .glossary_item_additional_attributes import GlossaryItemAdditionalAttributes, GlossaryItemAdditionalAttributesDict


class GlossaryItem(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The identifier of the Amazon DataZone domain in which the business glossary exists."""

    id: str
    """The identifier of the glossary."""

    name: str
    """The name of the glossary."""

    owning_project_id: str = Field(alias="owningProjectId")
    """The identifier of the project that owns the business glosary."""

    description: Optional[str] = UNSET
    """The business glossary description."""

    status: StatusGlossaryItemOrStr
    """The business glossary status."""

    usage_restrictions: Optional[list[UsageRestrictionOrStr]] = Field(default=UNSET, alias="usageRestrictions")
    """The usage restrictions associated with a goverened glossary term."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the glossary was created."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The Amazon DataZone user who created the glossary."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The timestamp of when the business glossary was updated."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The Amazon DataZone user who updated the business glossary."""

    additional_attributes: Optional[GlossaryItemAdditionalAttributes] = Field(
        default=UNSET, alias="additionalAttributes"
    )


class GlossaryItemDict(TypedDict):
    domain_id: str
    id: str
    name: str
    owning_project_id: str
    description: NotRequired[str]
    status: StatusGlossaryItemOrStr
    usage_restrictions: NotRequired[list[UsageRestrictionOrStr]]
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
    additional_attributes: NotRequired[GlossaryItemAdditionalAttributesDict]
