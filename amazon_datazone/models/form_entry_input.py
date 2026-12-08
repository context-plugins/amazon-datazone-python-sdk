from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FormEntryInput(SdkBaseModel):
    type_identifier: str = Field(alias="typeIdentifier")
    """The type ID of the form entry."""

    type_revision: str = Field(alias="typeRevision")
    """The type revision of the form entry."""

    required: Optional[bool] = UNSET
    """Specifies whether a form entry is required."""


class FormEntryInputDict(TypedDict):
    type_identifier: str
    type_revision: str
    required: NotRequired[bool]
