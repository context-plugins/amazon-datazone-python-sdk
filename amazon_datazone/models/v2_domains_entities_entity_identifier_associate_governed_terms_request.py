from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class V2DomainsEntitiesEntityIdentifierAssociateGovernedTermsRequest(SdkBaseModel):
    governed_glossary_terms: list[str] = Field(alias="governedGlossaryTerms")
    """The glossary terms in a restricted glossary."""


class V2DomainsEntitiesEntityIdentifierAssociateGovernedTermsRequestDict(TypedDict):
    governed_glossary_terms: list[str]
