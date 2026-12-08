from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_data_zone_group_profiles_api import StatusAmazonDataZoneGroupProfilesApiOrStr


class CreateGroupProfileOutput(SdkBaseModel):
    domain_id: Optional[str] = Field(default=UNSET, alias="domainId")
    """The identifier of the Amazon DataZone domain in which the group profile is created."""

    id: Optional[str] = UNSET
    """The identifier of the group profile."""

    status: Optional[StatusAmazonDataZoneGroupProfilesApiOrStr] = UNSET
    """The status of the group profile."""

    group_name: Optional[str] = Field(default=UNSET, alias="groupName")
    """The name of the group for which group profile is created."""

    role_principal_arn: Optional[str] = Field(default=UNSET, alias="rolePrincipalArn")
    """The ARN of the IAM role principal. This role is associated with the group profile."""

    role_principal_id: Optional[str] = Field(default=UNSET, alias="rolePrincipalId")
    """The unique identifier of the IAM role principal. This principal is associated with the group profile."""


class CreateGroupProfileOutputDict(TypedDict):
    domain_id: NotRequired[str]
    id: NotRequired[str]
    status: NotRequired[StatusAmazonDataZoneGroupProfilesApiOrStr]
    group_name: NotRequired[str]
    role_principal_arn: NotRequired[str]
    role_principal_id: NotRequired[str]
