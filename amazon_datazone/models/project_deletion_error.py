from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProjectDeletionError(SdkBaseModel):
    code: Optional[str] = UNSET
    """The code of the project deletion error."""

    message: Optional[str] = UNSET
    """The message of the project deletion error."""


class ProjectDeletionErrorDict(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]
