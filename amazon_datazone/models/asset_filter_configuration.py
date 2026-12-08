from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .column_filter_configuration import ColumnFilterConfiguration, ColumnFilterConfigurationDict
from .row_filter_configuration import RowFilterConfiguration, RowFilterConfigurationDict


class AssetFilterConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    column_configuration: Optional[ColumnFilterConfiguration] = Field(default=UNSET, alias="columnConfiguration")
    row_configuration: Optional[RowFilterConfiguration] = Field(default=UNSET, alias="rowConfiguration")


class AssetFilterConfigurationDict(TypedDict):
    column_configuration: NotRequired[ColumnFilterConfigurationDict]
    row_configuration: NotRequired[RowFilterConfigurationDict]
