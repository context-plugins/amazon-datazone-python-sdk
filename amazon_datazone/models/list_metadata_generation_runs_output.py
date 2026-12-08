from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metadata_generation_run_item import MetadataGenerationRunItem, MetadataGenerationRunItemDict


class ListMetadataGenerationRunsOutput(SdkBaseModel):
    items: Optional[list[MetadataGenerationRunItem]] = UNSET
    """The results of the ListMetadataGenerationRuns action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of metadata generation runs is greater than the default value for the MaxResults parameter, or if
    you explicitly specify a value for MaxResults that is less than the number of metadata generation runs, the response
    includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to
    ListMetadataGenerationRuns to list the next set of revisions."""


class ListMetadataGenerationRunsOutputDict(TypedDict):
    items: NotRequired[list[MetadataGenerationRunItemDict]]
    next_token: NotRequired[str]
