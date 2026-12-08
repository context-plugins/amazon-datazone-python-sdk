from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceConfiguration(SdkBaseModel):
    identifier: str
    """The identifier of the resource configuration."""

    name: str
    """The name of the resource configuration."""

    description: Optional[str] = UNSET
    """The description of the resource configuration."""

    region: str
    """The Amazon Web Services Region of the resource configuration."""

    parameters: dict[str, str]
    """The parameters of the resource configuration."""


class ResourceConfigurationDict(TypedDict):
    identifier: str
    name: str
    description: NotRequired[str]
    region: str
    parameters: dict[str, str]
