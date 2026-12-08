from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_variant_jnvlzk import StatusVariantJnvlzkOrStr
from .enums.usage_restriction import UsageRestrictionOrStr
from .term_relations import TermRelations, TermRelationsDict


class UpdateGlossaryTermOutput(SdkBaseModel):
    id: str
    """The identifier of the business glossary term that is to be updated."""

    domain_id: str = Field(alias="domainId")
    """The identifier of the Amazon DataZone domain in which a business glossary term is to be updated."""

    glossary_id: str = Field(alias="glossaryId")
    """The identifier of the business glossary in which a term is to be updated."""

    name: str
    """The name to be updated as part of the UpdateGlossaryTerm action."""

    status: StatusVariantJnvlzkOrStr
    """The status to be updated as part of the UpdateGlossaryTerm action."""

    short_description: Optional[str] = Field(default=UNSET, alias="shortDescription")
    """The short description to be updated as part of the UpdateGlossaryTerm action."""

    long_description: Optional[str] = Field(default=UNSET, alias="longDescription")
    """The long description to be updated as part of the UpdateGlossaryTerm action."""

    term_relations: Optional[TermRelations] = Field(default=UNSET, alias="termRelations")
    usage_restrictions: Optional[list[UsageRestrictionOrStr]] = Field(default=UNSET, alias="usageRestrictions")
    """The usage restriction of a term within a restricted glossary."""


class UpdateGlossaryTermOutputDict(TypedDict):
    id: str
    domain_id: str
    glossary_id: str
    name: str
    status: StatusVariantJnvlzkOrStr
    short_description: NotRequired[str]
    long_description: NotRequired[str]
    term_relations: NotRequired[TermRelationsDict]
    usage_restrictions: NotRequired[list[UsageRestrictionOrStr]]
