from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LakehousePropertiesOutput(SdkBaseModel):
    glue_lineage_sync_enabled: Optional[bool] = Field(default=UNSET, alias="glueLineageSyncEnabled")
    """Specifies whether Glue lineage sync is enabled for tables managed by Glue crawlers."""


class LakehousePropertiesOutputDict(TypedDict):
    glue_lineage_sync_enabled: NotRequired[bool]
