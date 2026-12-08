from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AttributeErrorModel(SdkBaseModel):
    attribute_identifier: str = Field(alias="attributeIdentifier")
    """The attribute ID as part of the attribute error."""

    code: str
    """The code generated as part of the attribute error."""

    message: str
    """The message generated as part of the attribute error."""


class AttributeErrorModelDict(TypedDict):
    attribute_identifier: str
    code: str
    message: str
