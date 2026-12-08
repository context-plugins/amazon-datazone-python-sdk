from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_amazon_data_zone_notebook_runs_api import TypeAmazonDataZoneNotebookRunsApiOrStr


class TriggerSource(SdkBaseModel):
    type_: Optional[TypeAmazonDataZoneNotebookRunsApiOrStr] = Field(default=UNSET, alias="type")
    """The type of the trigger source. Valid values are MANUAL, SCHEDULED, and WORKFLOW."""

    name: Optional[str] = UNSET
    """The name of the trigger source."""


class TriggerSourceDict(TypedDict):
    type_: NotRequired[TypeAmazonDataZoneNotebookRunsApiOrStr]
    name: NotRequired[str]
