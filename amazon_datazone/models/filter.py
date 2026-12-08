from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.operator import OperatorOrStr


class Filter(SdkBaseModel):
    attribute: str
    """A search filter attribute in Amazon DataZone."""

    value: Optional[str] = UNSET
    """A search filter string value in Amazon DataZone."""

    int_value: Optional[int] = Field(default=UNSET, alias="intValue")
    """A search filter integer value in Amazon DataZone."""

    operator: Optional[OperatorOrStr] = UNSET
    """Specifies the search filter operator."""


class FilterDict(TypedDict):
    attribute: str
    value: NotRequired[str]
    int_value: NotRequired[int]
    operator: NotRequired[OperatorOrStr]
