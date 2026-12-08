from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EnvironmentParameter(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of an environment profile parameter."""

    value: Optional[str] = UNSET
    """The value of an environment profile parameter."""


class EnvironmentParameterDict(TypedDict):
    name: NotRequired[str]
    value: NotRequired[str]
