from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OverrideProjectOwnersPolicyGrantDetail(SdkBaseModel):
    include_child_domain_units: Optional[bool] = Field(default=UNSET, alias="includeChildDomainUnits")
    """Specifies whether the policy is inherited by child domain units."""


class OverrideProjectOwnersPolicyGrantDetailDict(TypedDict):
    include_child_domain_units: NotRequired[bool]
