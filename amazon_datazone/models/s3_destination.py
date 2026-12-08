from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3Destination(SdkBaseModel):
    uri: Optional[str] = UNSET
    """The Amazon Simple Storage Service URI of the exported notebook."""


class S3DestinationDict(TypedDict):
    uri: NotRequired[str]
