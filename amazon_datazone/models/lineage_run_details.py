from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lineage_sql_query_run_details import LineageSqlQueryRunDetails, LineageSqlQueryRunDetailsDict


class LineageRunDetails(SdkBaseModel):
    sql_query_run_details: Optional[LineageSqlQueryRunDetails] = Field(default=UNSET, alias="sqlQueryRunDetails")


class LineageRunDetailsDict(TypedDict):
    sql_query_run_details: NotRequired[LineageSqlQueryRunDetailsDict]
