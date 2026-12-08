from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FormInput(SdkBaseModel):
    form_name: str = Field(alias="formName")
    """The name of the metadata form."""

    type_identifier: Optional[str] = Field(default=UNSET, alias="typeIdentifier")
    """The ID of the metadata form type."""

    type_revision: Optional[str] = Field(default=UNSET, alias="typeRevision")
    """The revision of the metadata form type."""

    content: Optional[str] = UNSET
    """The content of the metadata form."""


class FormInputDict(TypedDict):
    form_name: str
    type_identifier: NotRequired[str]
    type_revision: NotRequired[str]
    content: NotRequired[str]
