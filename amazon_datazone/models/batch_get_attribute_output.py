from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .form_output import FormOutput, FormOutputDict


class BatchGetAttributeOutput(SdkBaseModel):
    attribute_identifier: str = Field(alias="attributeIdentifier")
    """The attribute ID."""

    forms: Optional[list[FormOutput]] = UNSET
    """The metadata forms that are part of the results of the BatchGetAttribute action."""


class BatchGetAttributeOutputDict(TypedDict):
    attribute_identifier: str
    forms: NotRequired[list[FormOutputDict]]
