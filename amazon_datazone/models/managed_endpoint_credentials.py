from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ManagedEndpointCredentials(SdkBaseModel):
    id: Optional[str] = UNSET
    """The identifier of the managed endpoint credentials."""

    token: Optional[str] = UNSET
    """The ARN of the managed endpoint credentials."""


class ManagedEndpointCredentialsDict(TypedDict):
    id: NotRequired[str]
    token: NotRequired[str]
