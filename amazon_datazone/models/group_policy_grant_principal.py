from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GroupPolicyGrantPrincipal(SdkBaseModel):
    """Exactly one member is set."""

    group_identifier: Optional[str] = Field(default=UNSET, alias="groupIdentifier")
    """The ID Of the group of the group principal."""


class GroupPolicyGrantPrincipalDict(TypedDict):
    group_identifier: NotRequired[str]
