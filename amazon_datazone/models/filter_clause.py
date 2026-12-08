from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class FilterClause(SdkBaseModel):
    """Exactly one member is set."""

    filter: Optional[Filter] = UNSET
    and_: Optional[list[FilterClause]] = Field(default=UNSET, alias="and")
    """The 'and' search filter clause in Amazon DataZone."""

    or_: Optional[list[FilterClause]] = Field(default=UNSET, alias="or")
    """The 'or' search filter clause in Amazon DataZone."""


class FilterClauseDict(TypedDict):
    filter: NotRequired[FilterDict]
    and_: NotRequired[list[FilterClauseDict]]
    or_: NotRequired[list[FilterClauseDict]]
