from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .detailed_glossary_term import DetailedGlossaryTerm, DetailedGlossaryTermDict
from .listing_summary import ListingSummary, ListingSummaryDict


class DataProductListing(SdkBaseModel):
    data_product_id: Optional[str] = Field(default=UNSET, alias="dataProductId")
    """The ID of the data product listing."""

    data_product_revision: Optional[str] = Field(default=UNSET, alias="dataProductRevision")
    """The revision of the data product listing."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp at which the data product listing was created."""

    forms: Optional[str] = UNSET
    """The metadata forms of the data product listing."""

    glossary_terms: Optional[list[DetailedGlossaryTerm]] = Field(default=UNSET, alias="glossaryTerms")
    """The glossary terms of the data product listing."""

    owning_project_id: Optional[str] = Field(default=UNSET, alias="owningProjectId")
    """The ID of the owning project of the data product listing."""

    items: Optional[list[ListingSummary]] = UNSET
    """The data assets of the data product listing."""


class DataProductListingDict(TypedDict):
    data_product_id: NotRequired[str]
    data_product_revision: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    forms: NotRequired[str]
    glossary_terms: NotRequired[list[DetailedGlossaryTermDict]]
    owning_project_id: NotRequired[str]
    items: NotRequired[list[ListingSummaryDict]]
