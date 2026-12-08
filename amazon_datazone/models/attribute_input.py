from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .form_input import FormInput, FormInputDict


class AttributeInput(SdkBaseModel):
    attribute_identifier: str = Field(alias="attributeIdentifier")
    """The ID of the attribute."""

    forms: list[FormInput]
    """The metadata forms as part of the attribute input."""


class AttributeInputDict(TypedDict):
    attribute_identifier: str
    forms: list[FormInputDict]
