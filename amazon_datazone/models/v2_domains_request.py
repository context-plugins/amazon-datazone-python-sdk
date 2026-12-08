from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.domain_version import DomainVersionOrStr
from .single_sign_on import SingleSignOn, SingleSignOnDict


class V2DomainsRequest(SdkBaseModel):
    name: str
    """The name of the Amazon DataZone domain."""

    description: Optional[str] = UNSET
    """The description of the Amazon DataZone domain."""

    single_sign_on: Optional[SingleSignOn] = Field(default=UNSET, alias="singleSignOn")
    domain_execution_role: Optional[str] = Field(default=UNSET, alias="domainExecutionRole")
    """The domain execution role that is created when an Amazon DataZone domain is created. The domain execution role is
    created in the Amazon Web Services account that houses the Amazon DataZone domain."""

    kms_key_identifier: Optional[str] = Field(default=UNSET, alias="kmsKeyIdentifier")
    """The identifier of the Amazon Web Services Key Management Service (KMS) key that is used to encrypt the Amazon
    DataZone domain, metadata, and reporting data."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags specified for the Amazon DataZone domain."""

    domain_version: Optional[DomainVersionOrStr] = Field(default=UNSET, alias="domainVersion")
    """The version of the domain that is created."""

    service_role: Optional[str] = Field(default=UNSET, alias="serviceRole")
    """The service role of the domain that is created."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that is provided to ensure the idempotency of the request."""


class V2DomainsRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    single_sign_on: NotRequired[SingleSignOnDict]
    domain_execution_role: NotRequired[str]
    kms_key_identifier: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    domain_version: NotRequired[DomainVersionOrStr]
    service_role: NotRequired[str]
    client_token: NotRequired[str]
