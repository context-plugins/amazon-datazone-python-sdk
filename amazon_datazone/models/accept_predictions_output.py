from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AcceptPredictionsOutput(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The identifier of the Amazon DataZone domain."""

    asset_id: str = Field(alias="assetId")
    """The ID of the asset."""

    revision: str
    """The revision that is to be made to the asset."""


class AcceptPredictionsOutputDict(TypedDict):
    domain_id: str
    asset_id: str
    revision: str
