from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AwsAccount(SdkBaseModel):
    """Exactly one member is set."""

    aws_account_id: Optional[str] = Field(default=UNSET, alias="awsAccountId")
    """The account ID of a project."""

    aws_account_id_path: Optional[str] = Field(default=UNSET, alias="awsAccountIdPath")
    """The account ID path of a project."""


class AwsAccountDict(TypedDict):
    aws_account_id: NotRequired[str]
    aws_account_id_path: NotRequired[str]
