from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .row_filter_expression import RowFilterExpression, RowFilterExpressionDict


class RowFilter(SdkBaseModel):
    """Exactly one member is set."""

    expression: Optional[RowFilterExpression] = UNSET
    """Exactly one member is set."""

    and_: Optional[list[RowFilter]] = Field(default=UNSET, alias="and")
    """The 'and' clause of the row filter."""

    or_: Optional[list[RowFilter]] = Field(default=UNSET, alias="or")
    """The 'or' clause of the row filter."""


class RowFilterDict(TypedDict):
    expression: NotRequired[RowFilterExpressionDict]
    and_: NotRequired[list[RowFilterDict]]
    or_: NotRequired[list[RowFilterDict]]
