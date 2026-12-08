from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lineage_run_details import LineageRunDetails, LineageRunDetailsDict


class JobRunDetails(SdkBaseModel):
    """Exactly one member is set."""

    lineage_run_details: Optional[LineageRunDetails] = Field(default=UNSET, alias="lineageRunDetails")


class JobRunDetailsDict(TypedDict):
    lineage_run_details: NotRequired[LineageRunDetailsDict]
