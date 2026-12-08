from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccountInfo(SdkBaseModel):
    aws_account_id: str = Field(alias="awsAccountId")
    """The account ID."""

    supported_regions: list[str] = Field(alias="supportedRegions")
    """The regions supported for an account within an account pool."""

    aws_account_name: Optional[str] = Field(default=UNSET, alias="awsAccountName")
    """The account name."""


class AccountInfoDict(TypedDict):
    aws_account_id: str
    supported_regions: list[str]
    aws_account_name: NotRequired[str]
