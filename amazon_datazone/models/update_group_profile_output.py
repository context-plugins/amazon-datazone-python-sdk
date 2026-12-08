from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_variant_kcqnwj import StatusVariantKcqnwjOrStr


class UpdateGroupProfileOutput(SdkBaseModel):
    domain_id: Optional[str] = Field(default=UNSET, alias="domainId")
    """The identifier of the Amazon DataZone domain in which a group profile is updated."""

    id: Optional[str] = UNSET
    """The identifier of the group profile that is updated."""

    status: Optional[StatusVariantKcqnwjOrStr] = UNSET
    """The status of the group profile that is updated."""

    group_name: Optional[str] = Field(default=UNSET, alias="groupName")
    """The name of the group profile that is updated."""

    role_principal_arn: Optional[str] = Field(default=UNSET, alias="rolePrincipalArn")
    """The ARN of the IAM role principal. This role is associated with the updated group profile."""

    role_principal_id: Optional[str] = Field(default=UNSET, alias="rolePrincipalId")
    """The unique identifier of the IAM role principal. This principal is associated with the updated group profile."""


class UpdateGroupProfileOutputDict(TypedDict):
    domain_id: NotRequired[str]
    id: NotRequired[str]
    status: NotRequired[StatusVariantKcqnwjOrStr]
    group_name: NotRequired[str]
    role_principal_arn: NotRequired[str]
    role_principal_id: NotRequired[str]
