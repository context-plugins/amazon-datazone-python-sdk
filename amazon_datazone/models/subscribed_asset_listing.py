from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .asset_scope import AssetScope, AssetScopeDict
from .detailed_glossary_term import DetailedGlossaryTerm, DetailedGlossaryTermDict
from .permissions import Permissions, PermissionsDict


class SubscribedAssetListing(SdkBaseModel):
    entity_id: Optional[str] = Field(default=UNSET, alias="entityId")
    """The identifier of the published asset for which the subscription grant is created."""

    entity_revision: Optional[str] = Field(default=UNSET, alias="entityRevision")
    """The revision of the published asset for which the subscription grant is created."""

    entity_type: Optional[str] = Field(default=UNSET, alias="entityType")
    """The type of the published asset for which the subscription grant is created."""

    forms: Optional[str] = UNSET
    """The forms attached to the published asset for which the subscription grant is created."""

    glossary_terms: Optional[list[DetailedGlossaryTerm]] = Field(default=UNSET, alias="glossaryTerms")
    """The glossary terms attached to the published asset for which the subscription grant is created."""

    asset_scope: Optional[AssetScope] = Field(default=UNSET, alias="assetScope")
    permissions: Optional[Permissions] = UNSET
    """Exactly one member is set."""


class SubscribedAssetListingDict(TypedDict):
    entity_id: NotRequired[str]
    entity_revision: NotRequired[str]
    entity_type: NotRequired[str]
    forms: NotRequired[str]
    glossary_terms: NotRequired[list[DetailedGlossaryTermDict]]
    asset_scope: NotRequired[AssetScopeDict]
    permissions: NotRequired[PermissionsDict]
