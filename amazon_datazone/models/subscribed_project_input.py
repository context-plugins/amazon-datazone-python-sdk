from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SubscribedProjectInput(SdkBaseModel):
    identifier: Optional[str] = UNSET
    """The identifier of the project that is to be given a subscription grant."""


class SubscribedProjectInputDict(TypedDict):
    identifier: NotRequired[str]
