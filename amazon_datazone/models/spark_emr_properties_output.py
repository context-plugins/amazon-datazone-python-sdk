from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.governance_type import GovernanceTypeOrStr
from .managed_endpoint_credentials import ManagedEndpointCredentials, ManagedEndpointCredentialsDict
from .username_password import UsernamePassword, UsernamePasswordDict


class SparkEmrPropertiesOutput(SdkBaseModel):
    compute_arn: Optional[str] = Field(default=UNSET, alias="computeArn")
    """The compute ARN of the Spark EMR."""

    credentials: Optional[UsernamePassword] = UNSET
    credentials_expiration: Optional[str] = Field(default=UNSET, alias="credentialsExpiration")
    """The credential expiration of the Spark EMR."""

    governance_type: Optional[GovernanceTypeOrStr] = Field(default=UNSET, alias="governanceType")
    """The governance type of the Spark EMR."""

    instance_profile_arn: Optional[str] = Field(default=UNSET, alias="instanceProfileArn")
    """The instance profile ARN of the Spark EMR."""

    java_virtual_env: Optional[str] = Field(default=UNSET, alias="javaVirtualEnv")
    """The Java virtual env of the Spark EMR."""

    livy_endpoint: Optional[str] = Field(default=UNSET, alias="livyEndpoint")
    """The livy endpoint of the Spark EMR."""

    log_uri: Optional[str] = Field(default=UNSET, alias="logUri")
    """The log URI of the Spark EMR."""

    python_virtual_env: Optional[str] = Field(default=UNSET, alias="pythonVirtualEnv")
    """The Python virtual env of the Spark EMR."""

    runtime_role: Optional[str] = Field(default=UNSET, alias="runtimeRole")
    """The runtime role of the Spark EMR."""

    trusted_certificates_s3_uri: Optional[str] = Field(default=UNSET, alias="trustedCertificatesS3Uri")
    """The trusted certificate S3 URL of the Spark EMR."""

    certificate_data: Optional[str] = Field(default=UNSET, alias="certificateData")
    """The certificate data of the EMR on EKS cluster."""

    managed_endpoint_arn: Optional[str] = Field(default=UNSET, alias="managedEndpointArn")
    """The managed endpoint ARN of the EMR on EKS cluster."""

    managed_endpoint_credentials: Optional[ManagedEndpointCredentials] = Field(
        default=UNSET, alias="managedEndpointCredentials"
    )


class SparkEmrPropertiesOutputDict(TypedDict):
    compute_arn: NotRequired[str]
    credentials: NotRequired[UsernamePasswordDict]
    credentials_expiration: NotRequired[str]
    governance_type: NotRequired[GovernanceTypeOrStr]
    instance_profile_arn: NotRequired[str]
    java_virtual_env: NotRequired[str]
    livy_endpoint: NotRequired[str]
    log_uri: NotRequired[str]
    python_virtual_env: NotRequired[str]
    runtime_role: NotRequired[str]
    trusted_certificates_s3_uri: NotRequired[str]
    certificate_data: NotRequired[str]
    managed_endpoint_arn: NotRequired[str]
    managed_endpoint_credentials: NotRequired[ManagedEndpointCredentialsDict]
