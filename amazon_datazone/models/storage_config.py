from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StorageConfig(SdkBaseModel):
    project_s3_path: Optional[str] = Field(default=UNSET, alias="projectS3Path")
    """The Amazon Simple Storage Service path for the project storage."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The ARN of the KMS key used for encryption."""


class StorageConfigDict(TypedDict):
    project_s3_path: NotRequired[str]
    kms_key_arn: NotRequired[str]
