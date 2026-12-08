from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SubscribedUserInput(SdkBaseModel):
    identifier: Optional[str] = UNSET
    """The ID of the subscribed user."""


class SubscribedUserInputDict(TypedDict):
    identifier: NotRequired[str]
