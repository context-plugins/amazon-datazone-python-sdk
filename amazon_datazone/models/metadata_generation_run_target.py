from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MetadataGenerationRunTarget(SdkBaseModel):
    type_: Literal["ASSET"] = Field(default="ASSET", alias="type")
    """The type of the asset for which metadata was generated."""

    identifier: str
    """The ID of the metadata generation run's target."""

    revision: Optional[str] = UNSET
    """The revision of the asset for which metadata was generated."""


class MetadataGenerationRunTargetDict(TypedDict):
    type_: Literal["ASSET"]
    identifier: str
    revision: NotRequired[str]
