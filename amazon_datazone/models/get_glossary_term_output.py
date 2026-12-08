from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_get_glossary_term_output import StatusGetGlossaryTermOutputOrStr
from .enums.usage_restriction import UsageRestrictionOrStr
from .term_relations import TermRelations, TermRelationsDict


class GetGlossaryTermOutput(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The ID of the Amazon DataZone domain in which this business glossary term exists."""

    glossary_id: str = Field(alias="glossaryId")
    """The ID of the business glossary to which this term belongs."""

    id: str
    """The ID of the business glossary term."""

    name: str
    """The name of the business glossary term."""

    short_description: Optional[str] = Field(default=UNSET, alias="shortDescription")
    """The short decription of the business glossary term."""

    long_description: Optional[str] = Field(default=UNSET, alias="longDescription")
    """The long description of the business glossary term."""

    term_relations: Optional[TermRelations] = Field(default=UNSET, alias="termRelations")
    status: StatusGetGlossaryTermOutputOrStr
    """The status of the business glossary term."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the business glossary term was created."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The Amazon DataZone user who created the business glossary."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The timestamp of when the business glossary term was updated."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The Amazon DataZone user who updated the business glossary term."""

    usage_restrictions: Optional[list[UsageRestrictionOrStr]] = Field(default=UNSET, alias="usageRestrictions")
    """The usage restriction of a term within a restricted glossary."""


class GetGlossaryTermOutputDict(TypedDict):
    domain_id: str
    glossary_id: str
    id: str
    name: str
    short_description: NotRequired[str]
    long_description: NotRequired[str]
    term_relations: NotRequired[TermRelationsDict]
    status: StatusGetGlossaryTermOutputOrStr
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
    usage_restrictions: NotRequired[list[UsageRestrictionOrStr]]
