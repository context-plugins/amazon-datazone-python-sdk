from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.overall_deployment_status import OverallDeploymentStatusOrStr


class EnvironmentDeploymentDetails(SdkBaseModel):
    overall_deployment_status: Optional[OverallDeploymentStatusOrStr] = Field(
        default=UNSET, alias="overallDeploymentStatus"
    )
    """The overall deployment status of the environment."""

    environment_failure_reasons: Optional[dict[str, Any]] = Field(default=UNSET, alias="environmentFailureReasons")
    """Environment failure reasons."""


class EnvironmentDeploymentDetailsDict(TypedDict):
    overall_deployment_status: NotRequired[OverallDeploymentStatusOrStr]
    environment_failure_reasons: NotRequired[dict[str, Any]]
