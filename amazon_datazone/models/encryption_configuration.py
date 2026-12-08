from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EncryptionConfiguration(SdkBaseModel):
    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key to use for encryption. This field is required only when
    sseAlgorithm is set to aws:kms."""

    sse_algorithm: Optional[str] = Field(default=UNSET, alias="sseAlgorithm")
    """The server-side encryption algorithm to use. Valid values are AES256 for S3-managed encryption keys, or aws:kms
    for Amazon Web Services KMS-managed encryption keys. If you choose SSE-KMS encryption you must grant the S3 Tables
    maintenance principal access to your KMS key. For more information, see Permissions requirements for S3 Tables
    SSE-KMS encryption."""


class EncryptionConfigurationDict(TypedDict):
    kms_key_arn: NotRequired[str]
    sse_algorithm: NotRequired[str]
