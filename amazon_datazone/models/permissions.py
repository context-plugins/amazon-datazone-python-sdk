from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.s3 import S3OrStr


class Permissions(SdkBaseModel):
    """Exactly one member is set."""

    s3: Optional[list[S3OrStr]] = UNSET
    """The S3 details of the asset permissions."""


class PermissionsDict(TypedDict):
    s3: NotRequired[list[S3OrStr]]
