from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class HyperPodPropertiesInput(SdkBaseModel):
    cluster_name: str = Field(alias="clusterName")
    """The cluster name the hyper pod properties."""


class HyperPodPropertiesInputDict(TypedDict):
    cluster_name: str
