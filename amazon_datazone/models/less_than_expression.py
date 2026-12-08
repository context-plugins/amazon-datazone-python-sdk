from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LessThanExpression(SdkBaseModel):
    column_name: str = Field(alias="columnName")
    """The name of the column."""

    value: str
    """The value that might be less than the expression."""


class LessThanExpressionDict(TypedDict):
    column_name: str
    value: str
