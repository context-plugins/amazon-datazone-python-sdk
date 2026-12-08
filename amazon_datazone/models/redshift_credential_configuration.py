from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RedshiftCredentialConfiguration(SdkBaseModel):
    secret_manager_arn: str = Field(alias="secretManagerArn")
    """The ARN of a secret manager for an Amazon Redshift cluster."""


class RedshiftCredentialConfigurationDict(TypedDict):
    secret_manager_arn: str
