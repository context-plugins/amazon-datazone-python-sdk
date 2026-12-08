from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TimeSeriesDataPointFormOutput(SdkBaseModel):
    form_name: str = Field(alias="formName")
    """The name of the time series data points form."""

    type_identifier: str = Field(alias="typeIdentifier")
    """The ID of the type of the time series data points form."""

    type_revision: Optional[str] = Field(default=UNSET, alias="typeRevision")
    """The revision type of the time series data points form."""

    timestamp: str
    """The timestamp of the time series data points form."""

    content: Optional[str] = UNSET
    """The content of the time series data points form."""

    id: Optional[str] = UNSET
    """The ID of the time series data points form."""


class TimeSeriesDataPointFormOutputDict(TypedDict):
    form_name: str
    type_identifier: str
    type_revision: NotRequired[str]
    timestamp: str
    content: NotRequired[str]
    id: NotRequired[str]
