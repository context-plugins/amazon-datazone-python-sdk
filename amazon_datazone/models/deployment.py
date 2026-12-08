from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.deployment_status import DeploymentStatusOrStr
from .enums.deployment_type import DeploymentTypeOrStr
from .environment_error_model import EnvironmentErrorModel, EnvironmentErrorModelDict


class Deployment(SdkBaseModel):
    deployment_id: Optional[str] = Field(default=UNSET, alias="deploymentId")
    """The identifier of the last deployment of the environment."""

    deployment_type: Optional[DeploymentTypeOrStr] = Field(default=UNSET, alias="deploymentType")
    """The type of the last deployment of the environment."""

    deployment_status: Optional[DeploymentStatusOrStr] = Field(default=UNSET, alias="deploymentStatus")
    """The status of the last deployment of the environment."""

    failure_reason: Optional[EnvironmentErrorModel] = Field(default=UNSET, alias="failureReason")
    messages: Optional[list[str]] = UNSET
    """The messages of the last deployment of the environment."""

    is_deployment_complete: Optional[bool] = Field(default=UNSET, alias="isDeploymentComplete")
    """Specifies whether the last deployment of the environment is complete."""


class DeploymentDict(TypedDict):
    deployment_id: NotRequired[str]
    deployment_type: NotRequired[DeploymentTypeOrStr]
    deployment_status: NotRequired[DeploymentStatusOrStr]
    failure_reason: NotRequired[EnvironmentErrorModelDict]
    messages: NotRequired[list[str]]
    is_deployment_complete: NotRequired[bool]
