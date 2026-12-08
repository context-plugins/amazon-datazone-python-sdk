from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OwnerUserProperties(SdkBaseModel):
    user_identifier: str = Field(alias="userIdentifier")
    """The ID of the owner user."""


class OwnerUserPropertiesDict(TypedDict):
    user_identifier: str
