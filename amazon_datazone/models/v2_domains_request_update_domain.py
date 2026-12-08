from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .single_sign_on import SingleSignOn, SingleSignOnDict


class V2DomainsRequestUpdateDomain(SdkBaseModel):
    description: Optional[str] = UNSET
    """The description to be updated as part of the UpdateDomain action."""

    single_sign_on: Optional[SingleSignOn] = Field(default=UNSET, alias="singleSignOn")
    domain_execution_role: Optional[str] = Field(default=UNSET, alias="domainExecutionRole")
    """The domain execution role to be updated as part of the UpdateDomain action."""

    service_role: Optional[str] = Field(default=UNSET, alias="serviceRole")
    """The service role of the domain."""

    name: Optional[str] = UNSET
    """The name to be updated as part of the UpdateDomain action."""


class V2DomainsRequestUpdateDomainDict(TypedDict):
    description: NotRequired[str]
    single_sign_on: NotRequired[SingleSignOnDict]
    domain_execution_role: NotRequired[str]
    service_role: NotRequired[str]
    name: NotRequired[str]
