from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OwnerGroupProperties(SdkBaseModel):
    group_identifier: str = Field(alias="groupIdentifier")
    """The ID of the domain unit owners group."""


class OwnerGroupPropertiesDict(TypedDict):
    group_identifier: str
