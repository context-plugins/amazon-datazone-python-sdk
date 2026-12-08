from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class NotebookRunError(SdkBaseModel):
    message: str
    """The error message. The maximum length is 1024 characters."""


class NotebookRunErrorDict(TypedDict):
    message: str
