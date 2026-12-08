from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .notebook_summary import NotebookSummary, NotebookSummaryDict


class ListNotebooksOutput(SdkBaseModel):
    items: Optional[list[NotebookSummary]] = UNSET
    """The results of the ListNotebooks action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of notebooks is greater than the default value for the MaxResults parameter, or if you explicitly
    specify a value for MaxResults that is less than the number of notebooks, the response includes a pagination token
    named NextToken. You can specify this NextToken value in a subsequent call to ListNotebooks to list the next set of
    notebooks."""


class ListNotebooksOutputDict(TypedDict):
    items: NotRequired[list[NotebookSummaryDict]]
    next_token: NotRequired[str]
