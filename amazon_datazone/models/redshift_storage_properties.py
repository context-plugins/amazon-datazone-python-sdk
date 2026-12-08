from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RedshiftStorageProperties(SdkBaseModel):
    """Exactly one member is set."""

    cluster_name: Optional[str] = Field(default=UNSET, alias="clusterName")
    """The cluster name in the Amazon Redshift storage properties."""

    workgroup_name: Optional[str] = Field(default=UNSET, alias="workgroupName")
    """The workgroup name in the Amazon Redshift storage properties."""


class RedshiftStoragePropertiesDict(TypedDict):
    cluster_name: NotRequired[str]
    workgroup_name: NotRequired[str]
