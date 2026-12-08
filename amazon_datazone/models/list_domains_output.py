from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_summary import DomainSummary, DomainSummaryDict


class ListDomainsOutput(SdkBaseModel):
    items: list[DomainSummary]
    """The results of the ListDomains action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of domains is greater than the default value for the MaxResults parameter, or if you explicitly
    specify a value for MaxResults that is less than the number of domains, the response includes a pagination token
    named NextToken. You can specify this NextToken value in a subsequent call to ListDomains to list the next set of
    domains."""


class ListDomainsOutputDict(TypedDict):
    items: list[DomainSummaryDict]
    next_token: NotRequired[str]
