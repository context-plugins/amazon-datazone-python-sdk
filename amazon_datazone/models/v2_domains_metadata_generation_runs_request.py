from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_variant_vipskw import TypeVariantVipskwOrStr
from .enums.type_variant_xeozye import TypeVariantXeozyeOrStr
from .metadata_generation_run_target import MetadataGenerationRunTarget, MetadataGenerationRunTargetDict


class V2DomainsMetadataGenerationRunsRequest(SdkBaseModel):
    type_: Optional[TypeVariantXeozyeOrStr] = Field(default=UNSET, alias="type")
    """The type of the metadata generation run."""

    types: Optional[list[TypeVariantVipskwOrStr]] = UNSET
    """The types of the metadata generation run."""

    target: MetadataGenerationRunTarget
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure idempotency of the request. This field is automatically populated
    if not provided."""

    owning_project_identifier: str = Field(alias="owningProjectIdentifier")
    """The ID of the project that owns the asset for which you want to start a metadata generation run."""


class V2DomainsMetadataGenerationRunsRequestDict(TypedDict):
    type_: NotRequired[TypeVariantXeozyeOrStr]
    types: NotRequired[list[TypeVariantVipskwOrStr]]
    target: MetadataGenerationRunTargetDict
    client_token: NotRequired[str]
    owning_project_identifier: str
