from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class V2DomainsEntitiesEntityIdentifierDisassociateGovernedTermsRequest(SdkBaseModel):
    governed_glossary_terms: list[str] = Field(alias="governedGlossaryTerms")
    """The restricted glossary terms that you want to disassociate from an asset."""


class V2DomainsEntitiesEntityIdentifierDisassociateGovernedTermsRequestDict(TypedDict):
    governed_glossary_terms: list[str]
