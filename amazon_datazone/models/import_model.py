from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ImportModel(SdkBaseModel):
    name: str
    """The name of the import."""

    revision: str
    """The revision of the import."""


class ImportModelDict(TypedDict):
    name: str
    revision: str
