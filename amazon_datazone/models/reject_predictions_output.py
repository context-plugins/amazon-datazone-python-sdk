from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RejectPredictionsOutput(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The ID of the Amazon DataZone domain."""

    asset_id: str = Field(alias="assetId")
    """The ID of the asset."""

    asset_revision: str = Field(alias="assetRevision")
    """The revision that is to be made to the asset."""


class RejectPredictionsOutputDict(TypedDict):
    domain_id: str
    asset_id: str
    asset_revision: str
