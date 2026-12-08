from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SubscribedGroupInput(SdkBaseModel):
    identifier: Optional[str] = UNSET
    """The ID of the subscribed group."""


class SubscribedGroupInputDict(TypedDict):
    identifier: NotRequired[str]
