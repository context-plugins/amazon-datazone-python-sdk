from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MetadataFormSummary(SdkBaseModel):
    form_name: Optional[str] = Field(default=UNSET, alias="formName")
    """The form name of the metadata form."""

    type_name: str = Field(alias="typeName")
    """The type name of the metadata form."""

    type_revision: str = Field(alias="typeRevision")
    """The type revision of the metadata form."""


class MetadataFormSummaryDict(TypedDict):
    form_name: NotRequired[str]
    type_name: str
    type_revision: str
