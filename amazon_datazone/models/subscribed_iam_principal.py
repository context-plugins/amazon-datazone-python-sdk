from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SubscribedIamPrincipal(SdkBaseModel):
    principal_arn: Optional[str] = Field(default=UNSET, alias="principalArn")
    """The ARN of the subscribed IAM principal."""


class SubscribedIamPrincipalDict(TypedDict):
    principal_arn: NotRequired[str]
