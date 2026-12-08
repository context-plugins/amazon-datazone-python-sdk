from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rule_summary import RuleSummary, RuleSummaryDict


class ListRulesOutput(SdkBaseModel):
    items: list[RuleSummary]
    """The results of the ListRules action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of rules is greater than the default value for the MaxResults parameter, or if you explicitly
    specify a value for MaxResults that is less than the number of rules, the response includes a pagination token named
    NextToken. You can specify this NextToken value in a subsequent call to ListRules to list the next set of rules."""


class ListRulesOutputDict(TypedDict):
    items: list[RuleSummaryDict]
    next_token: NotRequired[str]
