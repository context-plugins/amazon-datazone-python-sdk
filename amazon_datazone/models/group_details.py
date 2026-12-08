from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GroupDetails(SdkBaseModel):
    group_id: str = Field(alias="groupId")
    """The identifier of the group in Amazon DataZone."""


class GroupDetailsDict(TypedDict):
    group_id: str
