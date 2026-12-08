from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_data_zone_glossary_terms_api import StatusAmazonDataZoneGlossaryTermsApiOrStr
from .term_relations import TermRelations, TermRelationsDict


class V2DomainsGlossaryTermsRequest(SdkBaseModel):
    glossary_identifier: str = Field(alias="glossaryIdentifier")
    """The ID of the business glossary in which this term is created."""

    name: str
    """The name of this business glossary term."""

    status: Optional[StatusAmazonDataZoneGlossaryTermsApiOrStr] = UNSET
    """The status of this business glossary term."""

    short_description: Optional[str] = Field(default=UNSET, alias="shortDescription")
    """The short description of this business glossary term."""

    long_description: Optional[str] = Field(default=UNSET, alias="longDescription")
    """The long description of this business glossary term."""

    term_relations: Optional[TermRelations] = Field(default=UNSET, alias="termRelations")
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that is provided to ensure the idempotency of the request."""


class V2DomainsGlossaryTermsRequestDict(TypedDict):
    glossary_identifier: str
    name: str
    status: NotRequired[StatusAmazonDataZoneGlossaryTermsApiOrStr]
    short_description: NotRequired[str]
    long_description: NotRequired[str]
    term_relations: NotRequired[TermRelationsDict]
    client_token: NotRequired[str]
