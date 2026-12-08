from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .asset_filter_configuration import AssetFilterConfiguration, AssetFilterConfigurationDict


class V2DomainsAssetsFiltersIdentifierRequest(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the asset filter."""

    description: Optional[str] = UNSET
    """The description of the asset filter."""

    configuration: Optional[AssetFilterConfiguration] = UNSET
    """Exactly one member is set."""


class V2DomainsAssetsFiltersIdentifierRequestDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    configuration: NotRequired[AssetFilterConfigurationDict]
