from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .asset_item_additional_attributes import AssetItemAdditionalAttributes, AssetItemAdditionalAttributesDict


class AssetItem(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The identifier of the Amazon DataZone domain in which the inventory asset exists."""

    identifier: str
    """the identifier of the Amazon DataZone inventory asset."""

    name: str
    """The name of the Amazon DataZone inventory asset."""

    type_identifier: str = Field(alias="typeIdentifier")
    """The identifier of the asset type of the specified Amazon DataZone inventory asset."""

    type_revision: str = Field(alias="typeRevision")
    """The revision of the inventory asset type."""

    external_identifier: Optional[str] = Field(default=UNSET, alias="externalIdentifier")
    """The external identifier of the Amazon DataZone inventory asset."""

    description: Optional[str] = UNSET
    """The description of an Amazon DataZone inventory asset."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the Amazon DataZone inventory asset was created."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The Amazon DataZone user who created the inventory asset."""

    first_revision_created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="firstRevisionCreatedAt")
    """The timestamp of when the first revision of the inventory asset was created."""

    first_revision_created_by: Optional[str] = Field(default=UNSET, alias="firstRevisionCreatedBy")
    """The Amazon DataZone user who created the first revision of the inventory asset."""

    glossary_terms: Optional[list[str]] = Field(default=UNSET, alias="glossaryTerms")
    """The glossary terms attached to the Amazon DataZone inventory asset."""

    owning_project_id: str = Field(alias="owningProjectId")
    """The identifier of the Amazon DataZone project that owns the inventory asset."""

    additional_attributes: Optional[AssetItemAdditionalAttributes] = Field(default=UNSET, alias="additionalAttributes")
    governed_glossary_terms: Optional[list[str]] = Field(default=UNSET, alias="governedGlossaryTerms")
    """The restricted glossary terms accociated with an asset."""


class AssetItemDict(TypedDict):
    domain_id: str
    identifier: str
    name: str
    type_identifier: str
    type_revision: str
    external_identifier: NotRequired[str]
    description: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    first_revision_created_at: NotRequired[RFC3339DateTime]
    first_revision_created_by: NotRequired[str]
    glossary_terms: NotRequired[list[str]]
    owning_project_id: str
    additional_attributes: NotRequired[AssetItemAdditionalAttributesDict]
    governed_glossary_terms: NotRequired[list[str]]
