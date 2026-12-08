from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .equal_to_expression import EqualToExpression, EqualToExpressionDict
from .greater_than_expression import GreaterThanExpression, GreaterThanExpressionDict
from .greater_than_or_equal_to_expression import GreaterThanOrEqualToExpression, GreaterThanOrEqualToExpressionDict
from .in_expression import InExpression, InExpressionDict
from .is_not_null_expression import IsNotNullExpression, IsNotNullExpressionDict
from .is_null_expression import IsNullExpression, IsNullExpressionDict
from .less_than_expression import LessThanExpression, LessThanExpressionDict
from .less_than_or_equal_to_expression import LessThanOrEqualToExpression, LessThanOrEqualToExpressionDict
from .like_expression import LikeExpression, LikeExpressionDict
from .not_equal_to_expression import NotEqualToExpression, NotEqualToExpressionDict
from .not_in_expression import NotInExpression, NotInExpressionDict
from .not_like_expression import NotLikeExpression, NotLikeExpressionDict


class RowFilterExpression(SdkBaseModel):
    """Exactly one member is set."""

    equal_to: Optional[EqualToExpression] = Field(default=UNSET, alias="equalTo")
    not_equal_to: Optional[NotEqualToExpression] = Field(default=UNSET, alias="notEqualTo")
    greater_than: Optional[GreaterThanExpression] = Field(default=UNSET, alias="greaterThan")
    less_than: Optional[LessThanExpression] = Field(default=UNSET, alias="lessThan")
    greater_than_or_equal_to: Optional[GreaterThanOrEqualToExpression] = Field(
        default=UNSET, alias="greaterThanOrEqualTo"
    )
    less_than_or_equal_to: Optional[LessThanOrEqualToExpression] = Field(default=UNSET, alias="lessThanOrEqualTo")
    is_null: Optional[IsNullExpression] = Field(default=UNSET, alias="isNull")
    is_not_null: Optional[IsNotNullExpression] = Field(default=UNSET, alias="isNotNull")
    in_: Optional[InExpression] = Field(default=UNSET, alias="in")
    not_in: Optional[NotInExpression] = Field(default=UNSET, alias="notIn")
    like: Optional[LikeExpression] = UNSET
    not_like: Optional[NotLikeExpression] = Field(default=UNSET, alias="notLike")


class RowFilterExpressionDict(TypedDict):
    equal_to: NotRequired[EqualToExpressionDict]
    not_equal_to: NotRequired[NotEqualToExpressionDict]
    greater_than: NotRequired[GreaterThanExpressionDict]
    less_than: NotRequired[LessThanExpressionDict]
    greater_than_or_equal_to: NotRequired[GreaterThanOrEqualToExpressionDict]
    less_than_or_equal_to: NotRequired[LessThanOrEqualToExpressionDict]
    is_null: NotRequired[IsNullExpressionDict]
    is_not_null: NotRequired[IsNotNullExpressionDict]
    in_: NotRequired[InExpressionDict]
    not_in: NotRequired[NotInExpressionDict]
    like: NotRequired[LikeExpressionDict]
    not_like: NotRequired[NotLikeExpressionDict]
