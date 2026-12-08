from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .designation_summary import DesignationSummary, DesignationSummaryDict


class ListDesignationsOutput(SdkBaseModel):
    items: Optional[list[DesignationSummary]] = UNSET
    """The designation summaries that ListDesignations returned. Each item contains summary information about a
    designation in the domain."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token that indicates that more results are available. Pass this token to a subsequent call to
    ListDesignations to retrieve the next page of results. If there are no more results, this value is null."""


class ListDesignationsOutputDict(TypedDict):
    items: NotRequired[list[DesignationSummaryDict]]
    next_token: NotRequired[str]
