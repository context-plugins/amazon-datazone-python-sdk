from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_data_zone_metadata_generation_runs_api import (
    StatusAmazonDataZoneMetadataGenerationRunsApiOrStr,
)
from .enums.type_amazon_data_zone_metadata_generation_runs_api import TypeAmazonDataZoneMetadataGenerationRunsApiOrStr
from .enums.type_variant_vipskw import TypeVariantVipskwOrStr
from .metadata_generation_run_target import MetadataGenerationRunTarget, MetadataGenerationRunTargetDict
from .metadata_generation_run_type_stat import MetadataGenerationRunTypeStat, MetadataGenerationRunTypeStatDict


class GetMetadataGenerationRunOutput(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The ID of the Amazon DataZone domain the metadata generation run of which you want to get."""

    id: str
    """The ID of the metadata generation run."""

    target: Optional[MetadataGenerationRunTarget] = UNSET
    status: Optional[StatusAmazonDataZoneMetadataGenerationRunsApiOrStr] = UNSET
    """The status of the metadata generation run."""

    type_: Optional[TypeAmazonDataZoneMetadataGenerationRunsApiOrStr] = Field(default=UNSET, alias="type")
    """The type of metadata generation run."""

    types: Optional[list[TypeVariantVipskwOrStr]] = UNSET
    """The types of the metadata generation run."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the metadata generation run was start."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The Amazon DataZone user who started the metadata generation run."""

    owning_project_id: str = Field(alias="owningProjectId")
    """The ID of the project that owns the assets for which you're running metadata generation."""

    type_stats: Optional[list[MetadataGenerationRunTypeStat]] = Field(default=UNSET, alias="typeStats")
    """The type stats included in the metadata generation run output details."""


class GetMetadataGenerationRunOutputDict(TypedDict):
    domain_id: str
    id: str
    target: NotRequired[MetadataGenerationRunTargetDict]
    status: NotRequired[StatusAmazonDataZoneMetadataGenerationRunsApiOrStr]
    type_: NotRequired[TypeAmazonDataZoneMetadataGenerationRunsApiOrStr]
    types: NotRequired[list[TypeVariantVipskwOrStr]]
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    owning_project_id: str
    type_stats: NotRequired[list[MetadataGenerationRunTypeStatDict]]
