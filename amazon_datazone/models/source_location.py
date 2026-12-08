from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_files_location import S3FilesLocation, S3FilesLocationDict


class SourceLocation(SdkBaseModel):
    """Exactly one member is set."""

    s3: Optional[str] = UNSET
    """The Amazon Simple Storage Service URI of the notebook source file."""

    s3_files: Optional[S3FilesLocation] = Field(default=UNSET, alias="s3Files")


class SourceLocationDict(TypedDict):
    s3: NotRequired[str]
    s3_files: NotRequired[S3FilesLocationDict]
