from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WorkflowsMwaaPropertiesOutput(SdkBaseModel):
    mwaa_environment_name: Optional[str] = Field(default=UNSET, alias="mwaaEnvironmentName")
    """The MWAA environment name."""


class WorkflowsMwaaPropertiesOutputDict(TypedDict):
    mwaa_environment_name: NotRequired[str]
