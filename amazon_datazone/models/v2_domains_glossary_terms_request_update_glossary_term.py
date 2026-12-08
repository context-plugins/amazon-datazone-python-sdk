from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_variant_jnvlzk import StatusVariantJnvlzkOrStr
from .term_relations import TermRelations, TermRelationsDict


class V2DomainsGlossaryTermsRequestUpdateGlossaryTerm(SdkBaseModel):
    glossary_identifier: Optional[str] = Field(default=UNSET, alias="glossaryIdentifier")
    """The identifier of the business glossary in which a term is to be updated."""

    name: Optional[str] = UNSET
    """The name to be updated as part of the UpdateGlossaryTerm action."""

    short_description: Optional[str] = Field(default=UNSET, alias="shortDescription")
    """The short description to be updated as part of the UpdateGlossaryTerm action."""

    long_description: Optional[str] = Field(default=UNSET, alias="longDescription")
    """The long description to be updated as part of the UpdateGlossaryTerm action."""

    term_relations: Optional[TermRelations] = Field(default=UNSET, alias="termRelations")
    status: Optional[StatusVariantJnvlzkOrStr] = UNSET
    """The status to be updated as part of the UpdateGlossaryTerm action."""


class V2DomainsGlossaryTermsRequestUpdateGlossaryTermDict(TypedDict):
    glossary_identifier: NotRequired[str]
    name: NotRequired[str]
    short_description: NotRequired[str]
    long_description: NotRequired[str]
    term_relations: NotRequired[TermRelationsDict]
    status: NotRequired[StatusVariantJnvlzkOrStr]
