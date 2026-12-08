from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_product_listing_item_additional_attributes import (
    DataProductListingItemAdditionalAttributes,
    DataProductListingItemAdditionalAttributesDict,
)
from .detailed_glossary_term import DetailedGlossaryTerm, DetailedGlossaryTermDict
from .listing_summary_item import ListingSummaryItem, ListingSummaryItemDict


class DataProductListingItem(SdkBaseModel):
    listing_id: Optional[str] = Field(default=UNSET, alias="listingId")
    """The ID of the listing."""

    listing_revision: Optional[str] = Field(default=UNSET, alias="listingRevision")
    """The revision of the listing."""

    name: Optional[str] = UNSET
    """The name of the asset of the data product."""

    entity_id: Optional[str] = Field(default=UNSET, alias="entityId")
    """The entity ID of the asset of the asset of the data product."""

    entity_revision: Optional[str] = Field(default=UNSET, alias="entityRevision")
    """The revision of the asset of the asset of the data product."""

    description: Optional[str] = UNSET
    """The description of the asset of the asset of the data product."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp at which the asset of the data product listing was created."""

    listing_created_by: Optional[str] = Field(default=UNSET, alias="listingCreatedBy")
    """The timestamp at which the listing was created."""

    listing_updated_by: Optional[str] = Field(default=UNSET, alias="listingUpdatedBy")
    """The user who updated the listing."""

    glossary_terms: Optional[list[DetailedGlossaryTerm]] = Field(default=UNSET, alias="glossaryTerms")
    """The glossary terms of the asset of the asset of the data product."""

    owning_project_id: Optional[str] = Field(default=UNSET, alias="owningProjectId")
    """The ID of the owning project of the asset of the data product."""

    additional_attributes: Optional[DataProductListingItemAdditionalAttributes] = Field(
        default=UNSET, alias="additionalAttributes"
    )
    items: Optional[list[ListingSummaryItem]] = UNSET
    """The data of the asset of the data product."""


class DataProductListingItemDict(TypedDict):
    listing_id: NotRequired[str]
    listing_revision: NotRequired[str]
    name: NotRequired[str]
    entity_id: NotRequired[str]
    entity_revision: NotRequired[str]
    description: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    listing_created_by: NotRequired[str]
    listing_updated_by: NotRequired[str]
    glossary_terms: NotRequired[list[DetailedGlossaryTermDict]]
    owning_project_id: NotRequired[str]
    additional_attributes: NotRequired[DataProductListingItemAdditionalAttributesDict]
    items: NotRequired[list[ListingSummaryItemDict]]
