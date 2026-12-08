from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .username_password import UsernamePassword, UsernamePasswordDict


class RedshiftCredentials(SdkBaseModel):
    """Exactly one member is set."""

    secret_arn: Optional[str] = Field(default=UNSET, alias="secretArn")
    """The secret ARN of the Amazon Redshift credentials of a connection."""

    username_password: Optional[UsernamePassword] = Field(default=UNSET, alias="usernamePassword")


class RedshiftCredentialsDict(TypedDict):
    secret_arn: NotRequired[str]
    username_password: NotRequired[UsernamePasswordDict]
