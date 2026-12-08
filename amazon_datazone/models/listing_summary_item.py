from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .detailed_glossary_term import DetailedGlossaryTerm, DetailedGlossaryTermDict


class ListingSummaryItem(SdkBaseModel):
    listing_id: Optional[str] = Field(default=UNSET, alias="listingId")
    """The ID of the data product listing."""

    listing_revision: Optional[str] = Field(default=UNSET, alias="listingRevision")
    """The revision of the data product listing."""

    glossary_terms: Optional[list[DetailedGlossaryTerm]] = Field(default=UNSET, alias="glossaryTerms")
    """The glossary terms of the data product listing."""


class ListingSummaryItemDict(TypedDict):
    listing_id: NotRequired[str]
    listing_revision: NotRequired[str]
    glossary_terms: NotRequired[list[DetailedGlossaryTermDict]]
