from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FailureCause(SdkBaseModel):
    message: Optional[str] = UNSET
    """The description of the error message."""


class FailureCauseDict(TypedDict):
    message: NotRequired[str]
