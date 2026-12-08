from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .subscribed_group_input import SubscribedGroupInput, SubscribedGroupInputDict
from .subscribed_iam_principal_input import SubscribedIamPrincipalInput, SubscribedIamPrincipalInputDict
from .subscribed_project_input import SubscribedProjectInput, SubscribedProjectInputDict
from .subscribed_user_input import SubscribedUserInput, SubscribedUserInputDict


class SubscribedPrincipalInput(SdkBaseModel):
    """Exactly one member is set."""

    project: Optional[SubscribedProjectInput] = UNSET
    user: Optional[SubscribedUserInput] = UNSET
    group: Optional[SubscribedGroupInput] = UNSET
    iam: Optional[SubscribedIamPrincipalInput] = UNSET


class SubscribedPrincipalInputDict(TypedDict):
    project: NotRequired[SubscribedProjectInputDict]
    user: NotRequired[SubscribedUserInputDict]
    group: NotRequired[SubscribedGroupInputDict]
    iam: NotRequired[SubscribedIamPrincipalInputDict]
