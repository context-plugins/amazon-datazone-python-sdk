from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.domain_version_domain_summary import DomainVersionDomainSummaryOrStr
from .enums.status_amazon_data_zone_domains_api import StatusAmazonDataZoneDomainsApiOrStr


class DomainSummary(SdkBaseModel):
    id: str
    """The ID of the Amazon DataZone domain."""

    name: str
    """A name of an Amazon DataZone domain."""

    description: Optional[str] = UNSET
    """A description of an Amazon DataZone domain."""

    arn: str
    """The ARN of the Amazon DataZone domain."""

    managed_account_id: str = Field(alias="managedAccountId")
    """The identifier of the Amazon Web Services account that manages the domain."""

    status: StatusAmazonDataZoneDomainsApiOrStr
    """The status of the Amazon DataZone domain."""

    portal_url: Optional[str] = Field(default=UNSET, alias="portalUrl")
    """The data portal URL for the Amazon DataZone domain."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """A timestamp of when a Amazon DataZone domain was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """A timestamp of when a Amazon DataZone domain was last updated."""

    domain_version: Optional[DomainVersionDomainSummaryOrStr] = Field(default=UNSET, alias="domainVersion")
    """The domain version."""


class DomainSummaryDict(TypedDict):
    id: str
    name: str
    description: NotRequired[str]
    arn: str
    managed_account_id: str
    status: StatusAmazonDataZoneDomainsApiOrStr
    portal_url: NotRequired[str]
    created_at: RFC3339DateTime
    last_updated_at: NotRequired[RFC3339DateTime]
    domain_version: NotRequired[DomainVersionDomainSummaryOrStr]
