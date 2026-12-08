from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SparkEmrPropertiesPatch(SdkBaseModel):
    compute_arn: Optional[str] = Field(default=UNSET, alias="computeArn")
    """The compute ARN in the Spark EMR properties patch."""

    instance_profile_arn: Optional[str] = Field(default=UNSET, alias="instanceProfileArn")
    """The instance profile ARN in the Spark EMR properties patch."""

    java_virtual_env: Optional[str] = Field(default=UNSET, alias="javaVirtualEnv")
    """The Java virtual evn in the Spark EMR properties patch."""

    log_uri: Optional[str] = Field(default=UNSET, alias="logUri")
    """The log URI in the Spark EMR properties patch."""

    python_virtual_env: Optional[str] = Field(default=UNSET, alias="pythonVirtualEnv")
    """The Python virtual env in the Spark EMR properties patch."""

    runtime_role: Optional[str] = Field(default=UNSET, alias="runtimeRole")
    """The runtime role in the Spark EMR properties patch."""

    trusted_certificates_s3_uri: Optional[str] = Field(default=UNSET, alias="trustedCertificatesS3Uri")
    """The trusted certificates S3 URI in the Spark EMR properties patch."""

    managed_endpoint_arn: Optional[str] = Field(default=UNSET, alias="managedEndpointArn")
    """The managed endpoint ARN of the EMR on EKS cluster."""


class SparkEmrPropertiesPatchDict(TypedDict):
    compute_arn: NotRequired[str]
    instance_profile_arn: NotRequired[str]
    java_virtual_env: NotRequired[str]
    log_uri: NotRequired[str]
    python_virtual_env: NotRequired[str]
    runtime_role: NotRequired[str]
    trusted_certificates_s3_uri: NotRequired[str]
    managed_endpoint_arn: NotRequired[str]
