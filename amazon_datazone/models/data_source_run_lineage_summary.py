from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.import_status import ImportStatusOrStr


class DataSourceRunLineageSummary(SdkBaseModel):
    import_status: Optional[ImportStatusOrStr] = Field(default=UNSET, alias="importStatus")
    """The import status that's part of the run lineage summary of a data source."""


class DataSourceRunLineageSummaryDict(TypedDict):
    import_status: NotRequired[ImportStatusOrStr]
