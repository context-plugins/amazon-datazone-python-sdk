from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SparkGlueArgs(SdkBaseModel):
    connection: Optional[str] = UNSET
    """The connection in the Spark Amazon Web Services Glue args."""


class SparkGlueArgsDict(TypedDict):
    connection: NotRequired[str]
