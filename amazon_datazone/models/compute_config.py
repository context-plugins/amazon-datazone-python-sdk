from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ComputeConfig(SdkBaseModel):
    instance_type: Optional[str] = Field(default=UNSET, alias="instanceType")
    """The instance type for the notebook run compute."""

    environment_version: Optional[str] = Field(default=UNSET, alias="environmentVersion")
    """The environment version for the notebook run compute."""


class ComputeConfigDict(TypedDict):
    instance_type: NotRequired[str]
    environment_version: NotRequired[str]
