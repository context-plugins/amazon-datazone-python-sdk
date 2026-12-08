from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LineageSqlQueryRunDetails(SdkBaseModel):
    query_start_time: Optional[str] = Field(default=UNSET, alias="queryStartTime")
    """The query start time in the SQL query run details of a data lineage run."""

    query_end_time: Optional[str] = Field(default=UNSET, alias="queryEndTime")
    """The query end time in the SQL query run details of a data lineage run."""

    total_queries_processed: Optional[int] = Field(default=UNSET, alias="totalQueriesProcessed")
    """The total queries processed in the SQL query run details of a data lineage run."""

    num_queries_failed: Optional[int] = Field(default=UNSET, alias="numQueriesFailed")
    """The number of queries that failed in the SQL query run details of a data lineage run."""

    error_messages: Optional[list[str]] = Field(default=UNSET, alias="errorMessages")
    """The error message of the SQL query run details of a data lineage run."""


class LineageSqlQueryRunDetailsDict(TypedDict):
    query_start_time: NotRequired[str]
    query_end_time: NotRequired[str]
    total_queries_processed: NotRequired[int]
    num_queries_failed: NotRequired[int]
    error_messages: NotRequired[list[str]]
