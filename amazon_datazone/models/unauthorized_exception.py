from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UnauthorizedException(SdkBaseModel):
    message: str


class UnauthorizedExceptionDict(TypedDict):
    message: str
