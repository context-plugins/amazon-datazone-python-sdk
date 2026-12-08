from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .asset_filter_configuration import AssetFilterConfiguration, AssetFilterConfigurationDict


class V2DomainsAssetsFiltersRequest(SdkBaseModel):
    name: str
    """The name of the asset filter."""

    description: Optional[str] = UNSET
    """The description of the asset filter."""

    configuration: AssetFilterConfiguration
    """Exactly one member is set."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that is provided to ensure the idempotency of the request."""


class V2DomainsAssetsFiltersRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    configuration: AssetFilterConfigurationDict
    client_token: NotRequired[str]
