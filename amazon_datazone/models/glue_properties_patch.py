from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .glue_connection_patch import GlueConnectionPatch, GlueConnectionPatchDict


class GluePropertiesPatch(SdkBaseModel):
    glue_connection_input: Optional[GlueConnectionPatch] = Field(default=UNSET, alias="glueConnectionInput")


class GluePropertiesPatchDict(TypedDict):
    glue_connection_input: NotRequired[GlueConnectionPatchDict]
