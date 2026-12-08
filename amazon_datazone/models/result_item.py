from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lineage_node_item import LineageNodeItem, LineageNodeItemDict


class ResultItem(SdkBaseModel):
    """Exactly one member is set."""

    lineage_node: Optional[LineageNodeItem] = Field(default=UNSET, alias="lineageNode")


class ResultItemDict(TypedDict):
    lineage_node: NotRequired[LineageNodeItemDict]
