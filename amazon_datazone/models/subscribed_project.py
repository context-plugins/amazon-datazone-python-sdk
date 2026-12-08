from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SubscribedProject(SdkBaseModel):
    id: Optional[str] = UNSET
    """The identifier of the project that has the subscription grant."""

    name: Optional[str] = UNSET
    """The name of the project that has the subscription grant."""


class SubscribedProjectDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
