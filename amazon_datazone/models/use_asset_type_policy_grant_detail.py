from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UseAssetTypePolicyGrantDetail(SdkBaseModel):
    domain_unit_id: Optional[str] = Field(default=UNSET, alias="domainUnitId")
    """The ID of the domain unit."""


class UseAssetTypePolicyGrantDetailDict(TypedDict):
    domain_unit_id: NotRequired[str]
