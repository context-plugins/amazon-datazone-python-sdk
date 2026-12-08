from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NameIdentifier(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name in the name identifier."""

    namespace: Optional[str] = UNSET
    """The namespace in the name identifier."""


class NameIdentifierDict(TypedDict):
    name: NotRequired[str]
    namespace: NotRequired[str]
