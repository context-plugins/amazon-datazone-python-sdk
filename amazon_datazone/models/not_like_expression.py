from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class NotLikeExpression(SdkBaseModel):
    column_name: str = Field(alias="columnName")
    """The name of the column."""

    value: str
    """The value that might not be like the expression."""


class NotLikeExpressionDict(TypedDict):
    column_name: str
    value: str
