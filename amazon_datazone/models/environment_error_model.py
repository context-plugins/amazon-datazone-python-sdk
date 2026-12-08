from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EnvironmentErrorModel(SdkBaseModel):
    code: Optional[str] = UNSET
    """The error code for the failure reason for the environment deployment."""

    message: str
    """The error message for the failure reason for the environment deployment."""


class EnvironmentErrorModelDict(TypedDict):
    code: NotRequired[str]
    message: str
