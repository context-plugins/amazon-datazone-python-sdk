from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ColumnFilterConfiguration(SdkBaseModel):
    included_column_names: Optional[list[str]] = Field(default=UNSET, alias="includedColumnNames")
    """Specifies whether to include column names."""


class ColumnFilterConfigurationDict(TypedDict):
    included_column_names: NotRequired[list[str]]
