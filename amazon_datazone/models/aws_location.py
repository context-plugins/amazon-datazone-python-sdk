from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AwsLocation(SdkBaseModel):
    access_role: Optional[str] = Field(default=UNSET, alias="accessRole")
    """The access role of a connection."""

    aws_account_id: Optional[str] = Field(default=UNSET, alias="awsAccountId")
    """The account ID of a connection."""

    aws_region: Optional[str] = Field(default=UNSET, alias="awsRegion")
    """The Region of a connection."""

    iam_connection_id: Optional[str] = Field(default=UNSET, alias="iamConnectionId")
    """The IAM connection ID of a connection."""


class AwsLocationDict(TypedDict):
    access_role: NotRequired[str]
    aws_account_id: NotRequired[str]
    aws_region: NotRequired[str]
    iam_connection_id: NotRequired[str]
