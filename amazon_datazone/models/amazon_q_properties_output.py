from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AmazonQPropertiesOutput(SdkBaseModel):
    is_enabled: bool = Field(alias="isEnabled")
    """Specifies whether Amazon Q is enabled for the connection."""

    profile_arn: Optional[str] = Field(default=UNSET, alias="profileArn")
    """The profile ARN of the connection's Amazon Q properties."""

    auth_mode: Optional[str] = Field(default=UNSET, alias="authMode")
    """The authentication mode of the connection's Amazon Q properties."""


class AmazonQPropertiesOutputDict(TypedDict):
    is_enabled: bool
    profile_arn: NotRequired[str]
    auth_mode: NotRequired[str]
