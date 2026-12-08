from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_unit_group_properties import DomainUnitGroupProperties, DomainUnitGroupPropertiesDict
from .domain_unit_user_properties import DomainUnitUserProperties, DomainUnitUserPropertiesDict


class DomainUnitOwnerProperties(SdkBaseModel):
    """Exactly one member is set."""

    user: Optional[DomainUnitUserProperties] = UNSET
    group: Optional[DomainUnitGroupProperties] = UNSET


class DomainUnitOwnerPropertiesDict(TypedDict):
    user: NotRequired[DomainUnitUserPropertiesDict]
    group: NotRequired[DomainUnitGroupPropertiesDict]
