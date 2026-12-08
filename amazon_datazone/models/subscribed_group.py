from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SubscribedGroup(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the subscribed group."""

    name: Optional[str] = UNSET
    """The name of the subscribed group."""


class SubscribedGroupDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
