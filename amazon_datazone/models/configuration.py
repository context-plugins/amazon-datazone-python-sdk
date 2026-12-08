from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Configuration(SdkBaseModel):
    classification: Optional[str] = UNSET
    """The classification of the connection configuration."""

    properties: Optional[dict[str, str]] = UNSET
    """The properties of the connection configuration."""


class ConfigurationDict(TypedDict):
    classification: NotRequired[str]
    properties: NotRequired[dict[str, str]]
