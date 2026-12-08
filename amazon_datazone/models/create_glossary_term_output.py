from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_data_zone_glossary_terms_api import StatusAmazonDataZoneGlossaryTermsApiOrStr
from .enums.usage_restriction import UsageRestrictionOrStr
from .term_relations import TermRelations, TermRelationsDict


class CreateGlossaryTermOutput(SdkBaseModel):
    id: str
    """The ID of this business glossary term."""

    domain_id: str = Field(alias="domainId")
    """The ID of the Amazon DataZone domain in which this business glossary term is created."""

    glossary_id: str = Field(alias="glossaryId")
    """The ID of the business glossary in which this term is created."""

    name: str
    """The name of this business glossary term."""

    status: StatusAmazonDataZoneGlossaryTermsApiOrStr
    """The status of this business glossary term."""

    short_description: Optional[str] = Field(default=UNSET, alias="shortDescription")
    """The short description of this business glossary term."""

    long_description: Optional[str] = Field(default=UNSET, alias="longDescription")
    """The long description of this business glossary term."""

    term_relations: Optional[TermRelations] = Field(default=UNSET, alias="termRelations")
    usage_restrictions: Optional[list[UsageRestrictionOrStr]] = Field(default=UNSET, alias="usageRestrictions")
    """The usage restriction of the restricted glossary."""


class CreateGlossaryTermOutputDict(TypedDict):
    id: str
    domain_id: str
    glossary_id: str
    name: str
    status: StatusAmazonDataZoneGlossaryTermsApiOrStr
    short_description: NotRequired[str]
    long_description: NotRequired[str]
    term_relations: NotRequired[TermRelationsDict]
    usage_restrictions: NotRequired[list[UsageRestrictionOrStr]]
