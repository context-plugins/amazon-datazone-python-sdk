from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter_expression import FilterExpression, FilterExpressionDict


class RelationalFilterConfiguration(SdkBaseModel):
    database_name: str = Field(alias="databaseName")
    """The database name specified in the relational filter configuration for the data source."""

    schema_name: Optional[str] = Field(default=UNSET, alias="schemaName")
    """The schema name specified in the relational filter configuration for the data source."""

    filter_expressions: Optional[list[FilterExpression]] = Field(default=UNSET, alias="filterExpressions")
    """The filter expressions specified in the relational filter configuration for the data source."""


class RelationalFilterConfigurationDict(TypedDict):
    database_name: str
    schema_name: NotRequired[str]
    filter_expressions: NotRequired[list[FilterExpressionDict]]
