from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RedshiftServerlessStorage(SdkBaseModel):
    workgroup_name: str = Field(alias="workgroupName")
    """The name of the Amazon Redshift Serverless workgroup."""


class RedshiftServerlessStorageDict(TypedDict):
    workgroup_name: str
