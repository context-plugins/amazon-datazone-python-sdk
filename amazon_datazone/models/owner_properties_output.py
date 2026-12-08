from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .owner_group_properties_output import OwnerGroupPropertiesOutput, OwnerGroupPropertiesOutputDict
from .owner_user_properties_output import OwnerUserPropertiesOutput, OwnerUserPropertiesOutputDict


class OwnerPropertiesOutput(SdkBaseModel):
    """Exactly one member is set."""

    user: Optional[OwnerUserPropertiesOutput] = UNSET
    group: Optional[OwnerGroupPropertiesOutput] = UNSET


class OwnerPropertiesOutputDict(TypedDict):
    user: NotRequired[OwnerUserPropertiesOutputDict]
    group: NotRequired[OwnerGroupPropertiesOutputDict]
