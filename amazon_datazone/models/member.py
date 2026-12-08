from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Member(SdkBaseModel):
    """Exactly one member is set."""

    user_identifier: Optional[str] = Field(default=UNSET, alias="userIdentifier")
    """The user ID of a project member."""

    group_identifier: Optional[str] = Field(default=UNSET, alias="groupIdentifier")
    """The ID of the group of a project member."""


class MemberDict(TypedDict):
    user_identifier: NotRequired[str]
    group_identifier: NotRequired[str]
