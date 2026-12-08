from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SparkEmrPropertiesInput(SdkBaseModel):
    compute_arn: Optional[str] = Field(default=UNSET, alias="computeArn")
    """The compute ARN of Spark EMR."""

    instance_profile_arn: Optional[str] = Field(default=UNSET, alias="instanceProfileArn")
    """The instance profile ARN of Spark EMR."""

    java_virtual_env: Optional[str] = Field(default=UNSET, alias="javaVirtualEnv")
    """The java virtual env of the Spark EMR."""

    log_uri: Optional[str] = Field(default=UNSET, alias="logUri")
    """The log URI of the Spark EMR."""

    python_virtual_env: Optional[str] = Field(default=UNSET, alias="pythonVirtualEnv")
    """The Python virtual env of the Spark EMR."""

    runtime_role: Optional[str] = Field(default=UNSET, alias="runtimeRole")
    """The runtime role of the Spark EMR."""

    trusted_certificates_s3_uri: Optional[str] = Field(default=UNSET, alias="trustedCertificatesS3Uri")
    """The certificates S3 URI of the Spark EMR."""

    managed_endpoint_arn: Optional[str] = Field(default=UNSET, alias="managedEndpointArn")
    """The managed endpoint ARN of the EMR on EKS cluster."""


class SparkEmrPropertiesInputDict(TypedDict):
    compute_arn: NotRequired[str]
    instance_profile_arn: NotRequired[str]
    java_virtual_env: NotRequired[str]
    log_uri: NotRequired[str]
    python_virtual_env: NotRequired[str]
    runtime_role: NotRequired[str]
    trusted_certificates_s3_uri: NotRequired[str]
    managed_endpoint_arn: NotRequired[str]
