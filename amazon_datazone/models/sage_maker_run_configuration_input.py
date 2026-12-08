from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SageMakerRunConfigurationInput(SdkBaseModel):
    tracking_assets: dict[str, Any] = Field(alias="trackingAssets")
    """The tracking assets of the Amazon SageMaker run."""


class SageMakerRunConfigurationInputDict(TypedDict):
    tracking_assets: dict[str, Any]
