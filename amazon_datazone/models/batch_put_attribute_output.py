from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchPutAttributeOutput(SdkBaseModel):
    attribute_identifier: str = Field(alias="attributeIdentifier")
    """The attribute ID."""


class BatchPutAttributeOutputDict(TypedDict):
    attribute_identifier: str
