from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .time_series_data_point_form_input import TimeSeriesDataPointFormInput, TimeSeriesDataPointFormInputDict


class V2DomainsEntitiesEntityIdentifierTimeSeriesDataPointsRequest(SdkBaseModel):
    forms: list[TimeSeriesDataPointFormInput]
    """The forms that contain the data points that you want to post."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that is provided to ensure the idempotency of the request."""


class V2DomainsEntitiesEntityIdentifierTimeSeriesDataPointsRequestDict(TypedDict):
    forms: list[TimeSeriesDataPointFormInputDict]
    client_token: NotRequired[str]
