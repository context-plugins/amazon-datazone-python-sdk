from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NotificationResource(SdkBaseModel):
    type_: Literal["PROJECT"] = Field(default="PROJECT", alias="type")
    """The type of the resource mentioned in a notification."""

    id: str
    """The ID of the resource mentioned in a notification."""

    name: Optional[str] = UNSET
    """The name of the resource mentioned in a notification."""


class NotificationResourceDict(TypedDict):
    type_: Literal["PROJECT"]
    id: str
    name: NotRequired[str]
