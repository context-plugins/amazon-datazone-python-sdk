from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IamPropertiesOutput(SdkBaseModel):
    environment_id: Optional[str] = Field(default=UNSET, alias="environmentId")
    """The environment ID of the connection."""

    glue_lineage_sync_enabled: Optional[bool] = Field(default=UNSET, alias="glueLineageSyncEnabled")
    """Specifies whether Amazon Web Services Glue lineage sync is enabled for a connection."""


class IamPropertiesOutputDict(TypedDict):
    environment_id: NotRequired[str]
    glue_lineage_sync_enabled: NotRequired[bool]
