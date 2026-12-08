from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resolution_strategy import ResolutionStrategyOrStr


class AccountPoolSummary(SdkBaseModel):
    domain_id: Optional[str] = Field(default=UNSET, alias="domainId")
    """The ID of the domain."""

    id: Optional[str] = UNSET
    """The ID of the account pool."""

    name: Optional[str] = UNSET
    """The name of the account pool."""

    resolution_strategy: Optional[ResolutionStrategyOrStr] = Field(default=UNSET, alias="resolutionStrategy")
    """The mechanism used to resolve the account selection from the account pool."""

    domain_unit_id: Optional[str] = Field(default=UNSET, alias="domainUnitId")
    """The ID of the domain unit."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The user who created the account pool."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The user who updated the account pool."""


class AccountPoolSummaryDict(TypedDict):
    domain_id: NotRequired[str]
    id: NotRequired[str]
    name: NotRequired[str]
    resolution_strategy: NotRequired[ResolutionStrategyOrStr]
    domain_unit_id: NotRequired[str]
    created_by: NotRequired[str]
    updated_by: NotRequired[str]
