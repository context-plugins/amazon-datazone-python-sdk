from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SageMakerRunConfigurationOutput(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon SageMaker account ID."""

    region: Optional[str] = UNSET
    """The Amazon SageMaker Region."""

    tracking_assets: dict[str, Any] = Field(alias="trackingAssets")
    """The tracking assets of the Amazon SageMaker."""


class SageMakerRunConfigurationOutputDict(TypedDict):
    account_id: NotRequired[str]
    region: NotRequired[str]
    tracking_assets: dict[str, Any]
