from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AddToProjectMemberPoolPolicyGrantDetail(SdkBaseModel):
    include_child_domain_units: Optional[bool] = Field(default=UNSET, alias="includeChildDomainUnits")
    """Specifies whether the policy grant is applied to child domain units."""


class AddToProjectMemberPoolPolicyGrantDetailDict(TypedDict):
    include_child_domain_units: NotRequired[bool]
