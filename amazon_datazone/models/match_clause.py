from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .entity_pattern import EntityPattern, EntityPatternDict
from .relation_pattern import RelationPattern, RelationPatternDict


class MatchClause(SdkBaseModel):
    """Exactly one member is set."""

    relation_pattern: Optional[RelationPattern] = Field(default=UNSET, alias="relationPattern")
    entity_pattern: Optional[EntityPattern] = Field(default=UNSET, alias="entityPattern")


class MatchClauseDict(TypedDict):
    relation_pattern: NotRequired[RelationPatternDict]
    entity_pattern: NotRequired[EntityPatternDict]
