from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AwsConsoleLinkParameters(SdkBaseModel):
    uri: Optional[str] = UNSET
    """The URI of the console link specified as part of the environment action."""


class AwsConsoleLinkParametersDict(TypedDict):
    uri: NotRequired[str]
