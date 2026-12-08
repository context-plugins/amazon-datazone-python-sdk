from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_glossary_term_item import StatusGlossaryTermItemOrStr
from .enums.usage_restriction import UsageRestrictionOrStr
from .glossary_term_item_additional_attributes import (
    GlossaryTermItemAdditionalAttributes,
    GlossaryTermItemAdditionalAttributesDict,
)
from .term_relations import TermRelations, TermRelationsDict


class GlossaryTermItem(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The identifier of the Amazon DataZone domain in which the business glossary exists."""

    glossary_id: str = Field(alias="glossaryId")
    """The identifier of the business glossary to which the term belongs."""

    id: str
    """The identifier of the business glossary term."""

    name: str
    """The name of the business glossary term."""

    short_description: Optional[str] = Field(default=UNSET, alias="shortDescription")
    """The short description of the business glossary term."""

    usage_restrictions: Optional[list[UsageRestrictionOrStr]] = Field(default=UNSET, alias="usageRestrictions")
    """The usage restrictions associated with a goverened glossary term."""

    long_description: Optional[str] = Field(default=UNSET, alias="longDescription")
    """The long description of the business glossary term."""

    term_relations: Optional[TermRelations] = Field(default=UNSET, alias="termRelations")
    status: StatusGlossaryTermItemOrStr
    """The status of the business glossary term."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when a business glossary term was created."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The Amazon DataZone user who created the business glossary."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The timestamp of when a business glossary term was updated."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The Amazon DataZone user who updated the business glossary term."""

    additional_attributes: Optional[GlossaryTermItemAdditionalAttributes] = Field(
        default=UNSET, alias="additionalAttributes"
    )


class GlossaryTermItemDict(TypedDict):
    domain_id: str
    glossary_id: str
    id: str
    name: str
    short_description: NotRequired[str]
    usage_restrictions: NotRequired[list[UsageRestrictionOrStr]]
    long_description: NotRequired[str]
    term_relations: NotRequired[TermRelationsDict]
    status: StatusGlossaryTermItemOrStr
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
    additional_attributes: NotRequired[GlossaryTermItemAdditionalAttributesDict]
