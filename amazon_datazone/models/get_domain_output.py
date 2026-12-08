from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .delete_progress import DeleteProgress, DeleteProgressDict
from .enums.domain_version_get_domain_output import DomainVersionGetDomainOutputOrStr
from .enums.status_get_domain_output import StatusGetDomainOutputOrStr
from .failure_reason import FailureReason, FailureReasonDict
from .single_sign_on import SingleSignOn, SingleSignOnDict


class GetDomainOutput(SdkBaseModel):
    id: str
    """The identifier of the specified Amazon DataZone domain."""

    root_domain_unit_id: Optional[str] = Field(default=UNSET, alias="rootDomainUnitId")
    """The ID of the root domain in Amazon Datazone."""

    name: Optional[str] = UNSET
    """The name of the Amazon DataZone domain."""

    description: Optional[str] = UNSET
    """The description of the Amazon DataZone domain."""

    single_sign_on: Optional[SingleSignOn] = Field(default=UNSET, alias="singleSignOn")
    domain_execution_role: str = Field(alias="domainExecutionRole")
    """The domain execution role with which the Amazon DataZone domain is created."""

    arn: Optional[str] = UNSET
    """The ARN of the specified Amazon DataZone domain."""

    kms_key_identifier: Optional[str] = Field(default=UNSET, alias="kmsKeyIdentifier")
    """The identifier of the Amazon Web Services Key Management Service (KMS) key that is used to encrypt the Amazon
    DataZone domain, metadata, and reporting data."""

    status: StatusGetDomainOutputOrStr
    """The status of the specified Amazon DataZone domain."""

    portal_url: Optional[str] = Field(default=UNSET, alias="portalUrl")
    """The URL of the data portal for this Amazon DataZone domain."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the Amazon DataZone domain was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The timestamp of when the Amazon DataZone domain was last updated."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags specified for the Amazon DataZone domain."""

    domain_version: Optional[DomainVersionGetDomainOutputOrStr] = Field(default=UNSET, alias="domainVersion")
    """The version of the domain."""

    service_role: Optional[str] = Field(default=UNSET, alias="serviceRole")
    """The service role of the domain."""

    failure_reasons: Optional[list[FailureReason]] = Field(default=UNSET, alias="failureReasons")
    """The list of failure reasons for resources that Amazon DataZone could not delete during a cascade deletion of the
    domain."""

    delete_progress: Optional[DeleteProgress] = Field(default=UNSET, alias="deleteProgress")


class GetDomainOutputDict(TypedDict):
    id: str
    root_domain_unit_id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    single_sign_on: NotRequired[SingleSignOnDict]
    domain_execution_role: str
    arn: NotRequired[str]
    kms_key_identifier: NotRequired[str]
    status: StatusGetDomainOutputOrStr
    portal_url: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    tags: NotRequired[dict[str, str]]
    domain_version: NotRequired[DomainVersionGetDomainOutputOrStr]
    service_role: NotRequired[str]
    failure_reasons: NotRequired[list[FailureReasonDict]]
    delete_progress: NotRequired[DeleteProgressDict]
