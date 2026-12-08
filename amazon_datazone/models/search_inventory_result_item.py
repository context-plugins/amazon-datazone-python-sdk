from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .asset_item import AssetItem, AssetItemDict
from .data_product_result_item import DataProductResultItem, DataProductResultItemDict
from .glossary_item import GlossaryItem, GlossaryItemDict
from .glossary_term_item import GlossaryTermItem, GlossaryTermItemDict


class SearchInventoryResultItem(SdkBaseModel):
    """Exactly one member is set."""

    glossary_item: Optional[GlossaryItem] = Field(default=UNSET, alias="glossaryItem")
    glossary_term_item: Optional[GlossaryTermItem] = Field(default=UNSET, alias="glossaryTermItem")
    asset_item: Optional[AssetItem] = Field(default=UNSET, alias="assetItem")
    data_product_item: Optional[DataProductResultItem] = Field(default=UNSET, alias="dataProductItem")


class SearchInventoryResultItemDict(TypedDict):
    glossary_item: NotRequired[GlossaryItemDict]
    glossary_term_item: NotRequired[GlossaryTermItemDict]
    asset_item: NotRequired[AssetItemDict]
    data_product_item: NotRequired[DataProductResultItemDict]
