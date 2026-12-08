from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Resource(SdkBaseModel):
    provider: Optional[str] = UNSET
    """The provider of a provisioned resource of this Amazon DataZone environment."""

    name: Optional[str] = UNSET
    """The name of a provisioned resource of this Amazon DataZone environment."""

    value: str
    """The value of a provisioned resource of this Amazon DataZone environment."""

    type_: str = Field(alias="type")
    """The type of a provisioned resource of this Amazon DataZone environment."""


class ResourceDict(TypedDict):
    provider: NotRequired[str]
    name: NotRequired[str]
    value: str
    type_: str
