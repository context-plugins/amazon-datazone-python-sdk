from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class NotInExpression(SdkBaseModel):
    column_name: str = Field(alias="columnName")
    """The name of the column."""

    values: list[str]
    """The value that might not be in the expression."""


class NotInExpressionDict(TypedDict):
    column_name: str
    values: list[str]
