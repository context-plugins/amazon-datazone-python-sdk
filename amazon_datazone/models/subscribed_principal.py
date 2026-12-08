from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .subscribed_group import SubscribedGroup, SubscribedGroupDict
from .subscribed_iam_principal import SubscribedIamPrincipal, SubscribedIamPrincipalDict
from .subscribed_project import SubscribedProject, SubscribedProjectDict
from .subscribed_user import SubscribedUser, SubscribedUserDict


class SubscribedPrincipal(SdkBaseModel):
    """Exactly one member is set."""

    project: Optional[SubscribedProject] = UNSET
    user: Optional[SubscribedUser] = UNSET
    group: Optional[SubscribedGroup] = UNSET
    iam: Optional[SubscribedIamPrincipal] = UNSET


class SubscribedPrincipalDict(TypedDict):
    project: NotRequired[SubscribedProjectDict]
    user: NotRequired[SubscribedUserDict]
    group: NotRequired[SubscribedGroupDict]
    iam: NotRequired[SubscribedIamPrincipalDict]
