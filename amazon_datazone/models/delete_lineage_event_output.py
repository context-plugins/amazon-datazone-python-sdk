from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.processing_status import ProcessingStatusOrStr


class DeleteLineageEventOutput(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the lineage event."""

    domain_id: Optional[str] = Field(default=UNSET, alias="domainId")
    """The ID of the domain."""

    processing_status: Optional[ProcessingStatusOrStr] = Field(default=UNSET, alias="processingStatus")
    """The progressing status of the lineage event."""


class DeleteLineageEventOutputDict(TypedDict):
    id: NotRequired[str]
    domain_id: NotRequired[str]
    processing_status: NotRequired[ProcessingStatusOrStr]
