from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_source import AccountSource, AccountSourceDict
from .enums.resolution_strategy import ResolutionStrategyOrStr


class GetAccountPoolOutput(SdkBaseModel):
    domain_id: Optional[str] = Field(default=UNSET, alias="domainId")
    """The ID of the domain in which the account pool lives whose details are to be displayed."""

    name: Optional[str] = UNSET
    """The name of the account pool."""

    id: Optional[str] = UNSET
    """The ID of the account pool."""

    description: Optional[str] = UNSET
    """The description of the account pool."""

    resolution_strategy: Optional[ResolutionStrategyOrStr] = Field(default=UNSET, alias="resolutionStrategy")
    """The mechanism used to resolve the account selection from the account pool."""

    account_source: AccountSource = Field(alias="accountSource")
    """Exactly one member is set."""

    created_by: str = Field(alias="createdBy")
    """The user who created the account pool."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp at which the account pool was created."""

    last_updated_at: Optional[str] = Field(default=UNSET, alias="lastUpdatedAt")
    """The timestamp at which the account pool was last updated."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The user who last updated the account pool."""

    domain_unit_id: Optional[str] = Field(default=UNSET, alias="domainUnitId")
    """The domain unit ID of the account pool."""


class GetAccountPoolOutputDict(TypedDict):
    domain_id: NotRequired[str]
    name: NotRequired[str]
    id: NotRequired[str]
    description: NotRequired[str]
    resolution_strategy: NotRequired[ResolutionStrategyOrStr]
    account_source: AccountSourceDict
    created_by: str
    created_at: NotRequired[str]
    last_updated_at: NotRequired[str]
    updated_by: NotRequired[str]
    domain_unit_id: NotRequired[str]
