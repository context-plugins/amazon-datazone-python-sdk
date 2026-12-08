from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_metadata_generation_run_type_stat import StatusMetadataGenerationRunTypeStatOrStr
from .enums.type_metadata_generation_run_type_stat import TypeMetadataGenerationRunTypeStatOrStr


class MetadataGenerationRunTypeStat(SdkBaseModel):
    type_: TypeMetadataGenerationRunTypeStatOrStr = Field(alias="type")
    """The type of the metadata generation run type statistics."""

    status: StatusMetadataGenerationRunTypeStatOrStr
    """The status of the metadata generation run type statistics."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """The error message displayed if the action fails to run."""


class MetadataGenerationRunTypeStatDict(TypedDict):
    type_: TypeMetadataGenerationRunTypeStatOrStr
    status: StatusMetadataGenerationRunTypeStatOrStr
    error_message: NotRequired[str]
