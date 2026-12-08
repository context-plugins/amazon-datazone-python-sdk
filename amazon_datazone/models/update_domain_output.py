from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .single_sign_on import SingleSignOn, SingleSignOnDict


class UpdateDomainOutput(SdkBaseModel):
    id: str
    """The identifier of the Amazon DataZone domain."""

    root_domain_unit_id: Optional[str] = Field(default=UNSET, alias="rootDomainUnitId")
    """The ID of the root domain unit."""

    description: Optional[str] = UNSET
    """The description to be updated as part of the UpdateDomain action."""

    single_sign_on: Optional[SingleSignOn] = Field(default=UNSET, alias="singleSignOn")
    domain_execution_role: Optional[str] = Field(default=UNSET, alias="domainExecutionRole")
    """The domain execution role to be updated as part of the UpdateDomain action."""

    service_role: Optional[str] = Field(default=UNSET, alias="serviceRole")
    """The service role of the domain."""

    name: Optional[str] = UNSET
    """The name to be updated as part of the UpdateDomain action."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """Specifies the timestamp of when the domain was last updated."""


class UpdateDomainOutputDict(TypedDict):
    id: str
    root_domain_unit_id: NotRequired[str]
    description: NotRequired[str]
    single_sign_on: NotRequired[SingleSignOnDict]
    domain_execution_role: NotRequired[str]
    service_role: NotRequired[str]
    name: NotRequired[str]
    last_updated_at: NotRequired[RFC3339DateTime]
