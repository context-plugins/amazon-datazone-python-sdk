from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FailureReason(SdkBaseModel):
    id: Optional[str] = UNSET
    """The identifier of the resource that failed to delete."""

    message: Optional[str] = UNSET
    """The error message associated with the resource that failed to delete."""


class FailureReasonDict(TypedDict):
    id: NotRequired[str]
    message: NotRequired[str]
