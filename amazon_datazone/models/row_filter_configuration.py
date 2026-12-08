from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .row_filter import RowFilter, RowFilterDict


class RowFilterConfiguration(SdkBaseModel):
    row_filter: RowFilter = Field(alias="rowFilter")
    """Exactly one member is set."""

    sensitive: Optional[bool] = UNSET
    """Specifies whether the row filter is sensitive."""


class RowFilterConfigurationDict(TypedDict):
    row_filter: RowFilterDict
    sensitive: NotRequired[bool]
