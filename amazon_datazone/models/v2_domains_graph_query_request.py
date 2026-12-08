from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .additional_attributes import AdditionalAttributes, AdditionalAttributesDict
from .match_clause import MatchClause, MatchClauseDict


class V2DomainsGraphQueryRequest(SdkBaseModel):
    match: list[MatchClause]
    """List of query match clauses."""

    additional_attributes: Optional[AdditionalAttributes] = Field(default=UNSET, alias="additionalAttributes")


class V2DomainsGraphQueryRequestDict(TypedDict):
    match: list[MatchClauseDict]
    additional_attributes: NotRequired[AdditionalAttributesDict]
