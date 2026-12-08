from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MetadataFormReference(SdkBaseModel):
    type_identifier: str = Field(alias="typeIdentifier")
    """The type ID of the metadata form reference."""

    type_revision: str = Field(alias="typeRevision")
    """The type revision of the metadata form reference."""


class MetadataFormReferenceDict(TypedDict):
    type_identifier: str
    type_revision: str
