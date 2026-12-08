from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_unit_summary import DomainUnitSummary, DomainUnitSummaryDict


class ListDomainUnitsForParentOutput(SdkBaseModel):
    items: list[DomainUnitSummary]
    """The results returned by this action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of domain units is greater than the default value for the MaxResults parameter, or if you
    explicitly specify a value for MaxResults that is less than the number of domain units, the response includes a
    pagination token named NextToken. You can specify this NextToken value in a subsequent call to
    ListDomainUnitsForParent to list the next set of domain units."""


class ListDomainUnitsForParentOutputDict(TypedDict):
    items: list[DomainUnitSummaryDict]
    next_token: NotRequired[str]
