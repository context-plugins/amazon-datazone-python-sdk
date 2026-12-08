from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .s3_file import S3File, S3FileDict


class S3FilesLocation(SdkBaseModel):
    bucket: str
    """The name of the Amazon Simple Storage Service bucket that contains the files to import."""

    file_list: list[S3File] = Field(alias="fileList")
    """The files to import. Cells are created in the order in which you list the files. You can specify between 1 and
    100 files."""


class S3FilesLocationDict(TypedDict):
    bucket: str
    file_list: list[S3FileDict]
