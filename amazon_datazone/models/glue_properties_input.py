from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .glue_connection_input import GlueConnectionInput, GlueConnectionInputDict


class GluePropertiesInput(SdkBaseModel):
    glue_connection_input: Optional[GlueConnectionInput] = Field(default=UNSET, alias="glueConnectionInput")


class GluePropertiesInputDict(TypedDict):
    glue_connection_input: NotRequired[GlueConnectionInputDict]
