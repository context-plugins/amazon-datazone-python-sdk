from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UserPolicyGrantPrincipal(SdkBaseModel):
    """Exactly one member is set."""

    user_identifier: Optional[str] = Field(default=UNSET, alias="userIdentifier")
    """The user ID of the user policy grant principal."""

    all_users_grant_filter: Optional[dict[str, Any]] = Field(default=UNSET, alias="allUsersGrantFilter")


class UserPolicyGrantPrincipalDict(TypedDict):
    user_identifier: NotRequired[str]
    all_users_grant_filter: NotRequired[dict[str, Any]]
