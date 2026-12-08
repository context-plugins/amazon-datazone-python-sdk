from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.domain_version import DomainVersionOrStr
from .enums.status_amazon_data_zone_domains_api import StatusAmazonDataZoneDomainsApiOrStr
from .single_sign_on import SingleSignOn, SingleSignOnDict


class CreateDomainOutput(SdkBaseModel):
    id: str
    """The identifier of the Amazon DataZone domain."""

    root_domain_unit_id: Optional[str] = Field(default=UNSET, alias="rootDomainUnitId")
    """The ID of the root domain unit."""

    name: Optional[str] = UNSET
    """The name of the Amazon DataZone domain."""

    description: Optional[str] = UNSET
    """The description of the Amazon DataZone domain."""

    single_sign_on: Optional[SingleSignOn] = Field(default=UNSET, alias="singleSignOn")
    domain_execution_role: Optional[str] = Field(default=UNSET, alias="domainExecutionRole")
    """The domain execution role that is created when an Amazon DataZone domain is created. The domain execution role is
    created in the Amazon Web Services account that houses the Amazon DataZone domain."""

    arn: Optional[str] = UNSET
    """The ARN of the Amazon DataZone domain."""

    kms_key_identifier: Optional[str] = Field(default=UNSET, alias="kmsKeyIdentifier")
    """The identifier of the Amazon Web Services Key Management Service (KMS) key that is used to encrypt the Amazon
    DataZone domain, metadata, and reporting data."""

    status: Optional[StatusAmazonDataZoneDomainsApiOrStr] = UNSET
    """The status of the Amazon DataZone domain."""

    portal_url: Optional[str] = Field(default=UNSET, alias="portalUrl")
    """The URL of the data portal for this Amazon DataZone domain."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags specified for the Amazon DataZone domain."""

    domain_version: Optional[DomainVersionOrStr] = Field(default=UNSET, alias="domainVersion")
    """The version of the domain that is created."""

    service_role: Optional[str] = Field(default=UNSET, alias="serviceRole")
    """Te service role of the domain that is created."""


class CreateDomainOutputDict(TypedDict):
    id: str
    root_domain_unit_id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    single_sign_on: NotRequired[SingleSignOnDict]
    domain_execution_role: NotRequired[str]
    arn: NotRequired[str]
    kms_key_identifier: NotRequired[str]
    status: NotRequired[StatusAmazonDataZoneDomainsApiOrStr]
    portal_url: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    domain_version: NotRequired[DomainVersionOrStr]
    service_role: NotRequired[str]
