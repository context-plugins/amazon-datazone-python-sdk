from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SubscribedIamPrincipalInput(SdkBaseModel):
    identifier: Optional[str] = UNSET
    """The ARN of the subscribed IAM principal."""


class SubscribedIamPrincipalInputDict(TypedDict):
    identifier: NotRequired[str]
