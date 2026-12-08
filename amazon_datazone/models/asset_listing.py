from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .detailed_glossary_term import DetailedGlossaryTerm, DetailedGlossaryTermDict
from .time_series_data_point_summary_form_output import (
    TimeSeriesDataPointSummaryFormOutput,
    TimeSeriesDataPointSummaryFormOutputDict,
)


class AssetListing(SdkBaseModel):
    asset_id: Optional[str] = Field(default=UNSET, alias="assetId")
    """The identifier of an asset published in an Amazon DataZone catalog."""

    asset_revision: Optional[str] = Field(default=UNSET, alias="assetRevision")
    """The revision of an asset published in an Amazon DataZone catalog."""

    asset_type: Optional[str] = Field(default=UNSET, alias="assetType")
    """The type of an asset published in an Amazon DataZone catalog."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when an asset published in an Amazon DataZone catalog was created."""

    forms: Optional[str] = UNSET
    """The metadata forms attached to an asset published in an Amazon DataZone catalog."""

    latest_time_series_data_point_forms: Optional[list[TimeSeriesDataPointSummaryFormOutput]] = Field(
        default=UNSET, alias="latestTimeSeriesDataPointForms"
    )
    """The latest time series data points forms included in the additional attributes of an asset."""

    glossary_terms: Optional[list[DetailedGlossaryTerm]] = Field(default=UNSET, alias="glossaryTerms")
    """The glossary terms attached to an asset published in an Amazon DataZone catalog."""

    governed_glossary_terms: Optional[list[DetailedGlossaryTerm]] = Field(default=UNSET, alias="governedGlossaryTerms")
    """The restricted glossary terms associated with an asset."""

    owning_project_id: Optional[str] = Field(default=UNSET, alias="owningProjectId")
    """The identifier of the project where an asset published in an Amazon DataZone catalog exists."""


class AssetListingDict(TypedDict):
    asset_id: NotRequired[str]
    asset_revision: NotRequired[str]
    asset_type: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    forms: NotRequired[str]
    latest_time_series_data_point_forms: NotRequired[list[TimeSeriesDataPointSummaryFormOutputDict]]
    glossary_terms: NotRequired[list[DetailedGlossaryTermDict]]
    governed_glossary_terms: NotRequired[list[DetailedGlossaryTermDict]]
    owning_project_id: NotRequired[str]
