from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_data_zone_metadata_generation_runs_api import (
    StatusAmazonDataZoneMetadataGenerationRunsApiOrStr,
)
from .enums.type_variant_vipskw import TypeVariantVipskwOrStr
from .enums.type_variant_xeozye import TypeVariantXeozyeOrStr


class StartMetadataGenerationRunOutput(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The ID of the Amazon DataZone domain in which the metadata generation run was started."""

    id: str
    """The ID of the metadata generation run."""

    status: Optional[StatusAmazonDataZoneMetadataGenerationRunsApiOrStr] = UNSET
    """The status of the metadata generation run."""

    type_: Optional[TypeVariantXeozyeOrStr] = Field(default=UNSET, alias="type")
    """The type of the metadata generation run."""

    types: Optional[list[TypeVariantVipskwOrStr]] = UNSET
    """The types of the metadata generation run."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp at which the metadata generation run was started."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The ID of the user who started the metadata generation run."""

    owning_project_id: Optional[str] = Field(default=UNSET, alias="owningProjectId")
    """The ID of the project that owns the asset for which the metadata generation run was started."""


class StartMetadataGenerationRunOutputDict(TypedDict):
    domain_id: str
    id: str
    status: NotRequired[StatusAmazonDataZoneMetadataGenerationRunsApiOrStr]
    type_: NotRequired[TypeVariantXeozyeOrStr]
    types: NotRequired[list[TypeVariantVipskwOrStr]]
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    owning_project_id: NotRequired[str]
