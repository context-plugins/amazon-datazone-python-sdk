from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IamPropertiesPatch(SdkBaseModel):
    glue_lineage_sync_enabled: Optional[bool] = Field(default=UNSET, alias="glueLineageSyncEnabled")
    """Specifies whether Amazon Web Services Glue lineage sync is enabled for a connection."""


class IamPropertiesPatchDict(TypedDict):
    glue_lineage_sync_enabled: NotRequired[bool]
