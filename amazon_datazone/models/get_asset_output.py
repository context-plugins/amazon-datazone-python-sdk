from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .asset_listing_details import AssetListingDetails, AssetListingDetailsDict
from .form_output import FormOutput, FormOutputDict
from .time_series_data_point_summary_form_output import (
    TimeSeriesDataPointSummaryFormOutput,
    TimeSeriesDataPointSummaryFormOutputDict,
)


class GetAssetOutput(SdkBaseModel):
    id: str
    """The ID of the asset."""

    name: str
    """The name of the asset."""

    type_identifier: str = Field(alias="typeIdentifier")
    """The ID of the asset type."""

    type_revision: str = Field(alias="typeRevision")
    """The revision of the asset type."""

    external_identifier: Optional[str] = Field(default=UNSET, alias="externalIdentifier")
    """The external ID of the asset."""

    revision: str
    """The revision of the asset."""

    description: Optional[str] = UNSET
    """The description of the Amazon DataZone asset."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the asset was created."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The Amazon DataZone user who created the asset."""

    first_revision_created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="firstRevisionCreatedAt")
    """The timestamp of when the first revision of the asset was created."""

    first_revision_created_by: Optional[str] = Field(default=UNSET, alias="firstRevisionCreatedBy")
    """The Amazon DataZone user who created the first revision of the asset."""

    glossary_terms: Optional[list[str]] = Field(default=UNSET, alias="glossaryTerms")
    """The business glossary terms attached to the asset."""

    governed_glossary_terms: Optional[list[str]] = Field(default=UNSET, alias="governedGlossaryTerms")
    """The restricted glossary terms attached to an asset."""

    owning_project_id: str = Field(alias="owningProjectId")
    """The ID of the project that owns the asset."""

    domain_id: str = Field(alias="domainId")
    """The ID of the Amazon DataZone domain to which the asset belongs."""

    listing: Optional[AssetListingDetails] = UNSET
    forms_output: list[FormOutput] = Field(alias="formsOutput")
    """The metadata forms attached to the asset."""

    read_only_forms_output: Optional[list[FormOutput]] = Field(default=UNSET, alias="readOnlyFormsOutput")
    """The read-only metadata forms attached to the asset."""

    latest_time_series_data_point_forms_output: Optional[list[TimeSeriesDataPointSummaryFormOutput]] = Field(
        default=UNSET, alias="latestTimeSeriesDataPointFormsOutput"
    )
    """The latest data point that was imported into the time series form for the asset."""


class GetAssetOutputDict(TypedDict):
    id: str
    name: str
    type_identifier: str
    type_revision: str
    external_identifier: NotRequired[str]
    revision: str
    description: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    first_revision_created_at: NotRequired[RFC3339DateTime]
    first_revision_created_by: NotRequired[str]
    glossary_terms: NotRequired[list[str]]
    governed_glossary_terms: NotRequired[list[str]]
    owning_project_id: str
    domain_id: str
    listing: NotRequired[AssetListingDetailsDict]
    forms_output: list[FormOutputDict]
    read_only_forms_output: NotRequired[list[FormOutputDict]]
    latest_time_series_data_point_forms_output: NotRequired[list[TimeSeriesDataPointSummaryFormOutputDict]]
