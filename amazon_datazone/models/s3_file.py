from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class S3File(SdkBaseModel):
    key: str
    """The key of the Amazon Simple Storage Service object to import."""


class S3FileDict(TypedDict):
    key: str
