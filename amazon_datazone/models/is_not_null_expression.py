from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IsNotNullExpression(SdkBaseModel):
    column_name: str = Field(alias="columnName")
    """The name of the column."""


class IsNotNullExpressionDict(TypedDict):
    column_name: str
