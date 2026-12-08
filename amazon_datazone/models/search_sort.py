from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.order import OrderOrStr


class SearchSort(SdkBaseModel):
    attribute: str
    """The attribute detail of the way to sort search results."""

    order: Optional[OrderOrStr] = UNSET
    """The order detail of the wya to sort search results."""


class SearchSortDict(TypedDict):
    attribute: str
    order: NotRequired[OrderOrStr]
