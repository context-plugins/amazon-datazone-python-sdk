from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metadata_form_reference import MetadataFormReference, MetadataFormReferenceDict


class MetadataFormEnforcementDetail(SdkBaseModel):
    required_metadata_forms: Optional[list[MetadataFormReference]] = Field(default=UNSET, alias="requiredMetadataForms")
    """The required metadata forms."""


class MetadataFormEnforcementDetailDict(TypedDict):
    required_metadata_forms: NotRequired[list[MetadataFormReferenceDict]]
