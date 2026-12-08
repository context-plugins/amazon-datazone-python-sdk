from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_destination import S3Destination, S3DestinationDict


class OutputLocation(SdkBaseModel):
    """Exactly one member is set."""

    s3: Optional[S3Destination] = UNSET


class OutputLocationDict(TypedDict):
    s3: NotRequired[S3DestinationDict]
