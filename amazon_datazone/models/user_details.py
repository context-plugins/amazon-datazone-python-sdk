from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UserDetails(SdkBaseModel):
    user_id: str = Field(alias="userId")
    """The identifier of the Amazon DataZone user."""


class UserDetailsDict(TypedDict):
    user_id: str
