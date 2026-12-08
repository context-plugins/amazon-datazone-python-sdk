from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DomainUnitUserProperties(SdkBaseModel):
    user_id: Optional[str] = Field(default=UNSET, alias="userId")
    """The ID of teh domain unit user."""


class DomainUnitUserPropertiesDict(TypedDict):
    user_id: NotRequired[str]
