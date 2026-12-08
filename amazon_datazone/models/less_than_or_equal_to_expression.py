from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LessThanOrEqualToExpression(SdkBaseModel):
    column_name: str = Field(alias="columnName")
    """The name of the column."""

    value: str
    """The value that might be less than or equal to an expression."""


class LessThanOrEqualToExpressionDict(TypedDict):
    column_name: str
    value: str
