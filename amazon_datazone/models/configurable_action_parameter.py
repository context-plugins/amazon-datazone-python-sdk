from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConfigurableActionParameter(SdkBaseModel):
    key: Optional[str] = UNSET
    """The key of the configurable action parameter."""

    value: Optional[str] = UNSET
    """The value of the configurable action parameter."""


class ConfigurableActionParameterDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]
