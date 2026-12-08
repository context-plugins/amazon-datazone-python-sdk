from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class JobRunError(SdkBaseModel):
    message: str
    """The job run error message."""


class JobRunErrorDict(TypedDict):
    message: str
