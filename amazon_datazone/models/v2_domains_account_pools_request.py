from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_source import AccountSource, AccountSourceDict


class V2DomainsAccountPoolsRequest(SdkBaseModel):
    name: str
    """The name of the account pool."""

    description: Optional[str] = UNSET
    """The description of the account pool."""

    resolution_strategy: Literal["MANUAL"] = Field(default="MANUAL", alias="resolutionStrategy")
    """The mechanism used to resolve the account selection from the account pool."""

    account_source: AccountSource = Field(alias="accountSource")
    """Exactly one member is set."""


class V2DomainsAccountPoolsRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    resolution_strategy: Literal["MANUAL"]
    account_source: AccountSourceDict
