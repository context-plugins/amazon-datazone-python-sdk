from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_source import AccountSource, AccountSourceDict
from .enums.resolution_strategy import ResolutionStrategyOrStr


class V2DomainsAccountPoolsRequestUpdateAccountPool(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the account pool that is to be updated."""

    description: Optional[str] = UNSET
    """The description of the account pool that is to be udpated."""

    resolution_strategy: Optional[ResolutionStrategyOrStr] = Field(default=UNSET, alias="resolutionStrategy")
    """The mechanism used to resolve the account selection from the account pool."""

    account_source: Optional[AccountSource] = Field(default=UNSET, alias="accountSource")
    """Exactly one member is set."""


class V2DomainsAccountPoolsRequestUpdateAccountPoolDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    resolution_strategy: NotRequired[ResolutionStrategyOrStr]
    account_source: NotRequired[AccountSourceDict]
