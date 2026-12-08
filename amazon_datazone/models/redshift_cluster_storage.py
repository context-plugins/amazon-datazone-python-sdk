from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RedshiftClusterStorage(SdkBaseModel):
    cluster_name: str = Field(alias="clusterName")
    """The name of an Amazon Redshift cluster."""


class RedshiftClusterStorageDict(TypedDict):
    cluster_name: str
