from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .asset_listing_details import AssetListingDetails, AssetListingDetailsDict
from .form_output import FormOutput, FormOutputDict
from .prediction_configuration import PredictionConfiguration, PredictionConfigurationDict
from .time_series_data_point_summary_form_output import (
    TimeSeriesDataPointSummaryFormOutput,
    TimeSeriesDataPointSummaryFormOutputDict,
)


class CreateAssetRevisionOutput(SdkBaseModel):
    id: str
    """The unique identifier of the asset revision."""

    name: str
    """The revised name of the asset."""

    type_identifier: str = Field(alias="typeIdentifier")
    """The identifier of the revision type."""

    type_revision: str = Field(alias="typeRevision")
    """The revision type of the asset."""

    external_identifier: Optional[str] = Field(default=UNSET, alias="externalIdentifier")
    """The external identifier of the asset."""

    revision: str
    """The revision of the asset."""

    description: Optional[str] = UNSET
    """The revised asset description."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the asset revision occured."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The Amazon DataZone user who performed the asset revision."""

    first_revision_created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="firstRevisionCreatedAt")
    """The timestamp of when the first asset revision occured."""

    first_revision_created_by: Optional[str] = Field(default=UNSET, alias="firstRevisionCreatedBy")
    """The Amazon DataZone user who performed the first asset revision."""

    glossary_terms: Optional[list[str]] = Field(default=UNSET, alias="glossaryTerms")
    """The glossary terms that were attached to the asset as part of asset revision."""

    governed_glossary_terms: Optional[list[str]] = Field(default=UNSET, alias="governedGlossaryTerms")
    """The glossary terms in a restricted glossary."""

    owning_project_id: str = Field(alias="owningProjectId")
    """The unique identifier of the revised project that owns the asset."""

    domain_id: str = Field(alias="domainId")
    """The unique identifier of the Amazon DataZone domain where the asset was revised."""

    listing: Optional[AssetListingDetails] = UNSET
    forms_output: list[FormOutput] = Field(alias="formsOutput")
    """The metadata forms that were attached to the asset as part of the asset revision."""

    read_only_forms_output: Optional[list[FormOutput]] = Field(default=UNSET, alias="readOnlyFormsOutput")
    """The read-only metadata forms that were attached to the asset as part of the asset revision."""

    latest_time_series_data_point_forms_output: Optional[list[TimeSeriesDataPointSummaryFormOutput]] = Field(
        default=UNSET, alias="latestTimeSeriesDataPointFormsOutput"
    )
    """The latest data point that was imported into the time series form for the asset."""

    prediction_configuration: Optional[PredictionConfiguration] = Field(default=UNSET, alias="predictionConfiguration")


class CreateAssetRevisionOutputDict(TypedDict):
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
    prediction_configuration: NotRequired[PredictionConfigurationDict]
