from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UsernamePassword(SdkBaseModel):
    password: str
    """The password of a connection."""

    username: str
    """The username of a connection."""


class UsernamePasswordDict(TypedDict):
    password: str
    username: str
