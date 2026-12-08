from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AthenaPropertiesOutput(SdkBaseModel):
    workgroup_name: Optional[str] = Field(default=UNSET, alias="workgroupName")
    """The Amazon Athena workgroup name of a connection."""


class AthenaPropertiesOutputDict(TypedDict):
    workgroup_name: NotRequired[str]
