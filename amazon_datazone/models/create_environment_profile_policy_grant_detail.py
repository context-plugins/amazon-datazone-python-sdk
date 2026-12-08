from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateEnvironmentProfilePolicyGrantDetail(SdkBaseModel):
    domain_unit_id: Optional[str] = Field(default=UNSET, alias="domainUnitId")
    """The ID of the domain unit."""


class CreateEnvironmentProfilePolicyGrantDetailDict(TypedDict):
    domain_unit_id: NotRequired[str]
