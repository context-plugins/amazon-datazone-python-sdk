from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LakehousePropertiesPatch(SdkBaseModel):
    glue_lineage_sync_enabled: Optional[bool] = Field(default=UNSET, alias="glueLineageSyncEnabled")
    """Specifies whether to enable Glue lineage sync for tables managed by Glue crawlers."""


class LakehousePropertiesPatchDict(TypedDict):
    glue_lineage_sync_enabled: NotRequired[bool]
