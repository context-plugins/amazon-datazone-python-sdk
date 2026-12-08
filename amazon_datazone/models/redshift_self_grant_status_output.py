from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .self_grant_status_detail import SelfGrantStatusDetail, SelfGrantStatusDetailDict


class RedshiftSelfGrantStatusOutput(SdkBaseModel):
    self_grant_status_details: list[SelfGrantStatusDetail] = Field(alias="selfGrantStatusDetails")
    """The details for the self granting status for an Amazon Redshift data source."""


class RedshiftSelfGrantStatusOutputDict(TypedDict):
    self_grant_status_details: list[SelfGrantStatusDetailDict]
