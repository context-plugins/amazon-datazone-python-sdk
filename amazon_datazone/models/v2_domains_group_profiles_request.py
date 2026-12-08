from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V2DomainsGroupProfilesRequest(SdkBaseModel):
    group_identifier: Optional[str] = Field(default=UNSET, alias="groupIdentifier")
    """The identifier of the group for which the group profile is created."""

    role_principal_arn: Optional[str] = Field(default=UNSET, alias="rolePrincipalArn")
    """The ARN of the IAM role that will be associated with the group profile. This role defines the permissions that
    group members will assume when accessing Amazon DataZone resources."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that is provided to ensure the idempotency of the request."""


class V2DomainsGroupProfilesRequestDict(TypedDict):
    group_identifier: NotRequired[str]
    role_principal_arn: NotRequired[str]
    client_token: NotRequired[str]
