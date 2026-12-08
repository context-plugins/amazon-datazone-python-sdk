from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeploymentProperties(SdkBaseModel):
    start_timeout_minutes: Optional[int] = Field(default=UNSET, alias="startTimeoutMinutes")
    """The start timeout of the environment blueprint deployment."""

    end_timeout_minutes: Optional[int] = Field(default=UNSET, alias="endTimeoutMinutes")
    """The end timeout of the environment blueprint deployment."""


class DeploymentPropertiesDict(TypedDict):
    start_timeout_minutes: NotRequired[int]
    end_timeout_minutes: NotRequired[int]
