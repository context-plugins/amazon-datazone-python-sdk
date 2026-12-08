from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Region(SdkBaseModel):
    """Exactly one member is set."""

    region_name: Optional[str] = Field(default=UNSET, alias="regionName")
    """The Amazon Web Services Region name."""

    region_name_path: Optional[str] = Field(default=UNSET, alias="regionNamePath")
    """The region name path."""


class RegionDict(TypedDict):
    region_name: NotRequired[str]
    region_name_path: NotRequired[str]
