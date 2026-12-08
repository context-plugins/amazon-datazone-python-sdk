from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OwnerGroupPropertiesOutput(SdkBaseModel):
    group_id: Optional[str] = Field(default=UNSET, alias="groupId")
    """The ID of the domain unit owners group."""


class OwnerGroupPropertiesOutputDict(TypedDict):
    group_id: NotRequired[str]
