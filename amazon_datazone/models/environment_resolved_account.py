from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EnvironmentResolvedAccount(SdkBaseModel):
    aws_account_id: str = Field(alias="awsAccountId")
    """The ID of the resolved account."""

    region_name: str = Field(alias="regionName")
    """The name of the resolved Region."""

    source_account_pool_id: Optional[str] = Field(default=UNSET, alias="sourceAccountPoolId")
    """The ID of the account pool."""


class EnvironmentResolvedAccountDict(TypedDict):
    aws_account_id: str
    region_name: str
    source_account_pool_id: NotRequired[str]
