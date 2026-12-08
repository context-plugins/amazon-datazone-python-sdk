from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UnauthorizedExceptionError(SdkBaseModel):
    message: str


class UnauthorizedExceptionErrorDict(TypedDict):
    message: str
