from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SearchInItem(SdkBaseModel):
    attribute: str
    """The search attribute."""


class SearchInItemDict(TypedDict):
    attribute: str
