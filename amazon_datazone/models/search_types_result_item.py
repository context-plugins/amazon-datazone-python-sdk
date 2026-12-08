from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .asset_type_item import AssetTypeItem, AssetTypeItemDict
from .form_type_data import FormTypeData, FormTypeDataDict
from .lineage_node_type_item import LineageNodeTypeItem, LineageNodeTypeItemDict


class SearchTypesResultItem(SdkBaseModel):
    """Exactly one member is set."""

    asset_type_item: Optional[AssetTypeItem] = Field(default=UNSET, alias="assetTypeItem")
    form_type_item: Optional[FormTypeData] = Field(default=UNSET, alias="formTypeItem")
    lineage_node_type_item: Optional[LineageNodeTypeItem] = Field(default=UNSET, alias="lineageNodeTypeItem")


class SearchTypesResultItemDict(TypedDict):
    asset_type_item: NotRequired[AssetTypeItemDict]
    form_type_item: NotRequired[FormTypeDataDict]
    lineage_node_type_item: NotRequired[LineageNodeTypeItemDict]
