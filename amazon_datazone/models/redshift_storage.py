from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .redshift_cluster_storage import RedshiftClusterStorage, RedshiftClusterStorageDict
from .redshift_serverless_storage import RedshiftServerlessStorage, RedshiftServerlessStorageDict


class RedshiftStorage(SdkBaseModel):
    """Exactly one member is set."""

    redshift_cluster_source: Optional[RedshiftClusterStorage] = Field(default=UNSET, alias="redshiftClusterSource")
    redshift_serverless_source: Optional[RedshiftServerlessStorage] = Field(
        default=UNSET, alias="redshiftServerlessSource"
    )


class RedshiftStorageDict(TypedDict):
    redshift_cluster_source: NotRequired[RedshiftClusterStorageDict]
    redshift_serverless_source: NotRequired[RedshiftServerlessStorageDict]
