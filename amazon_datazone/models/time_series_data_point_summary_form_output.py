from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TimeSeriesDataPointSummaryFormOutput(SdkBaseModel):
    form_name: str = Field(alias="formName")
    """The name of the time series data points summary form."""

    type_identifier: str = Field(alias="typeIdentifier")
    """The type ID of the time series data points summary form."""

    type_revision: Optional[str] = Field(default=UNSET, alias="typeRevision")
    """The type revision of the time series data points summary form."""

    timestamp: str
    """The timestamp of the time series data points summary form."""

    content_summary: Optional[str] = Field(default=UNSET, alias="contentSummary")
    """The content of the summary of the time series data points form."""

    id: Optional[str] = UNSET
    """The ID of the time series data points summary form."""


class TimeSeriesDataPointSummaryFormOutputDict(TypedDict):
    form_name: str
    type_identifier: str
    type_revision: NotRequired[str]
    timestamp: str
    content_summary: NotRequired[str]
    id: NotRequired[str]
