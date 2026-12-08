from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .asset_revision import AssetRevision, AssetRevisionDict


class ListAssetRevisionsOutput(SdkBaseModel):
    items: Optional[list[AssetRevision]] = UNSET
    """The results of the ListAssetRevisions action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of revisions is greater than the default value for the MaxResults parameter, or if you explicitly
    specify a value for MaxResults that is less than the number of revisions, the response includes a pagination token
    named NextToken. You can specify this NextToken value in a subsequent call to ListAssetRevisions to list the next
    set of revisions."""


class ListAssetRevisionsOutputDict(TypedDict):
    items: NotRequired[list[AssetRevisionDict]]
    next_token: NotRequired[str]
