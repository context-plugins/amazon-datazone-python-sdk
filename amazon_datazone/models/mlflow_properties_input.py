from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MlflowPropertiesInput(SdkBaseModel):
    tracking_server_arn: Optional[str] = Field(default=UNSET, alias="trackingServerArn")
    """The tracking server ARN as part of the MLflow properties of a connection."""


class MlflowPropertiesInputDict(TypedDict):
    tracking_server_arn: NotRequired[str]
