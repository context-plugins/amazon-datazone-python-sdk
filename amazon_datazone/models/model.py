from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Model(SdkBaseModel):
    """Exactly one member is set."""

    smithy: Optional[str] = UNSET
    """Indicates the smithy model of the API."""


class ModelDict(TypedDict):
    smithy: NotRequired[str]
