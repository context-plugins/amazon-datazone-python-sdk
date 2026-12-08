from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_product_revision import DataProductRevision, DataProductRevisionDict


class ListDataProductRevisionsOutput(SdkBaseModel):
    items: list[DataProductRevision]
    """The results of the ListDataProductRevisions action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of data product revisions is greater than the default value for the MaxResults parameter, or if
    you explicitly specify a value for MaxResults that is less than the number of data product revisions, the response
    includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to
    ListDataProductRevisions to list the next set of data product revisions."""


class ListDataProductRevisionsOutputDict(TypedDict):
    items: list[DataProductRevisionDict]
    next_token: NotRequired[str]
