from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FormEntryOutput(SdkBaseModel):
    type_name: str = Field(alias="typeName")
    """The name of the type of the form entry."""

    type_revision: str = Field(alias="typeRevision")
    """The type revision of the form entry."""

    required: Optional[bool] = UNSET
    """Specifies whether a form entry is required."""


class FormEntryOutputDict(TypedDict):
    type_name: str
    type_revision: str
    required: NotRequired[bool]
