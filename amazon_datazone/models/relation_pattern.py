from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.relation_direction import RelationDirectionOrStr


class RelationPattern(SdkBaseModel):
    relation_type: Literal["LINEAGE"] = Field(default="LINEAGE", alias="relationType")
    """The type of relation to query."""

    relation_direction: RelationDirectionOrStr = Field(alias="relationDirection")
    """The direction to query."""

    max_path_length: Optional[int] = Field(default=UNSET, alias="maxPathLength")
    """The number of hops to query."""


class RelationPatternDict(TypedDict):
    relation_type: Literal["LINEAGE"]
    relation_direction: RelationDirectionOrStr
    max_path_length: NotRequired[int]
