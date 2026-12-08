from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InExpression(SdkBaseModel):
    column_name: str = Field(alias="columnName")
    """The name of the column."""

    values: list[str]
    """The values that might be in the expression."""


class InExpressionDict(TypedDict):
    column_name: str
    values: list[str]
