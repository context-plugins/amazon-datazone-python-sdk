from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.orchestrator import OrchestratorOrStr


class HyperPodPropertiesOutput(SdkBaseModel):
    cluster_name: str = Field(alias="clusterName")
    """The cluster name the hyper pod properties."""

    cluster_arn: Optional[str] = Field(default=UNSET, alias="clusterArn")
    """The cluster ARN of the hyper pod properties."""

    orchestrator: Optional[OrchestratorOrStr] = UNSET
    """The orchestrator of the hyper pod properties."""


class HyperPodPropertiesOutputDict(TypedDict):
    cluster_name: str
    cluster_arn: NotRequired[str]
    orchestrator: NotRequired[OrchestratorOrStr]
