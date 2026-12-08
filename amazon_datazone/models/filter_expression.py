from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_amazon_data_zone_data_sources_api import TypeAmazonDataZoneDataSourcesApiOrStr


class FilterExpression(SdkBaseModel):
    type_: TypeAmazonDataZoneDataSourcesApiOrStr = Field(alias="type")
    """The search filter explresison type."""

    expression: str
    """The search filter expression."""


class FilterExpressionDict(TypedDict):
    type_: TypeAmazonDataZoneDataSourcesApiOrStr
    expression: str
