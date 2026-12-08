from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter_clause import FilterClause, FilterClauseDict


class EntityPattern(SdkBaseModel):
    entity_type: Literal["LINEAGE_NODE"] = Field(default="LINEAGE_NODE", alias="entityType")
    """The type of entity to be matched during the graph query."""

    identifier: str
    """The identifier of the root entity to start traversal from during the graph query."""

    filters: Optional[FilterClause] = UNSET
    """Exactly one member is set."""


class EntityPatternDict(TypedDict):
    entity_type: Literal["LINEAGE_NODE"]
    identifier: str
    filters: NotRequired[FilterClauseDict]
