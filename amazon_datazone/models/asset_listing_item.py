from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .asset_listing_item_additional_attributes import (
    AssetListingItemAdditionalAttributes,
    AssetListingItemAdditionalAttributesDict,
)
from .detailed_glossary_term import DetailedGlossaryTerm, DetailedGlossaryTermDict


class AssetListingItem(SdkBaseModel):
    listing_id: Optional[str] = Field(default=UNSET, alias="listingId")
    """The identifier of the listing (asset published in Amazon DataZone catalog)."""

    listing_revision: Optional[str] = Field(default=UNSET, alias="listingRevision")
    """The revision of the listing (asset published in Amazon DataZone catalog)."""

    name: Optional[str] = UNSET
    """The name of the inventory asset."""

    entity_id: Optional[str] = Field(default=UNSET, alias="entityId")
    """The identifier of the inventory asset."""

    entity_revision: Optional[str] = Field(default=UNSET, alias="entityRevision")
    """The revision of the inventory asset."""

    entity_type: Optional[str] = Field(default=UNSET, alias="entityType")
    """The type of the inventory asset."""

    description: Optional[str] = UNSET
    """The description of an asset published in an Amazon DataZone catalog."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when an asset published in an Amazon DataZone catalog was created."""

    listing_created_by: Optional[str] = Field(default=UNSET, alias="listingCreatedBy")
    """The Amazon DataZone user who created the listing."""

    listing_updated_by: Optional[str] = Field(default=UNSET, alias="listingUpdatedBy")
    """The Amazon DataZone user who updated the listing."""

    glossary_terms: Optional[list[DetailedGlossaryTerm]] = Field(default=UNSET, alias="glossaryTerms")
    """Glossary terms attached to the inventory asset."""

    governed_glossary_terms: Optional[list[DetailedGlossaryTerm]] = Field(default=UNSET, alias="governedGlossaryTerms")
    """The restricted glossary terms associated with an asset."""

    owning_project_id: Optional[str] = Field(default=UNSET, alias="owningProjectId")
    """The identifier of the project that owns the inventory asset."""

    additional_attributes: Optional[AssetListingItemAdditionalAttributes] = Field(
        default=UNSET, alias="additionalAttributes"
    )


class AssetListingItemDict(TypedDict):
    listing_id: NotRequired[str]
    listing_revision: NotRequired[str]
    name: NotRequired[str]
    entity_id: NotRequired[str]
    entity_revision: NotRequired[str]
    entity_type: NotRequired[str]
    description: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    listing_created_by: NotRequired[str]
    listing_updated_by: NotRequired[str]
    glossary_terms: NotRequired[list[DetailedGlossaryTermDict]]
    governed_glossary_terms: NotRequired[list[DetailedGlossaryTermDict]]
    owning_project_id: NotRequired[str]
    additional_attributes: NotRequired[AssetListingItemAdditionalAttributesDict]
