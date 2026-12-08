from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class NotebookExportError(SdkBaseModel):
    message: str
    """The error message. The maximum length is 256 characters."""


class NotebookExportErrorDict(TypedDict):
    message: str
