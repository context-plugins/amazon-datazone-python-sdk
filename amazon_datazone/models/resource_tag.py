from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.source import SourceOrStr


class ResourceTag(SdkBaseModel):
    key: str
    """The key of the resource tag of the project."""

    value: str
    """The value of the resource tag of the project."""

    source: SourceOrStr
    """The source of the resource tag of the project."""


class ResourceTagDict(TypedDict):
    key: str
    value: str
    source: SourceOrStr
