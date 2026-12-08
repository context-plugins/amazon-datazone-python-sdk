from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_info import AccountInfo, AccountInfoDict


class ListAccountsInAccountPoolOutput(SdkBaseModel):
    items: Optional[list[AccountInfo]] = UNSET
    """The results of the ListAccountsInAccountPool operation."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of accounts is greater than the default value for the MaxResults parameter, or if you explicitly
    specify a value for MaxResults that is less than the number of accounts, the response includes a pagination token
    named NextToken. You can specify this NextToken value in a subsequent call to ListAccountsInAccountPool to list the
    next set of accounts."""


class ListAccountsInAccountPoolOutputDict(TypedDict):
    items: NotRequired[list[AccountInfoDict]]
    next_token: NotRequired[str]
