from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteProgress(SdkBaseModel):
    successfully_deleted_project_count: Optional[int] = Field(default=UNSET, alias="successfullyDeletedProjectCount")
    """The number of projects that Amazon DataZone successfully deleted during the domain deletion."""


class DeleteProgressDict(TypedDict):
    successfully_deleted_project_count: NotRequired[int]
