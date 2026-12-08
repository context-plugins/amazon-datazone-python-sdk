from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteConnectionOutput(SdkBaseModel):
    status: Optional[str] = UNSET
    """The status of the action."""


class DeleteConnectionOutputDict(TypedDict):
    status: NotRequired[str]
