from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_parameters import ActionParameters, ActionParametersDict


class V2DomainsEnvironmentsActionsIdentifierRequest(SdkBaseModel):
    parameters: Optional[ActionParameters] = UNSET
    """Exactly one member is set."""

    name: Optional[str] = UNSET
    """The name of the environment action."""

    description: Optional[str] = UNSET
    """The description of the environment action."""


class V2DomainsEnvironmentsActionsIdentifierRequestDict(TypedDict):
    parameters: NotRequired[ActionParametersDict]
    name: NotRequired[str]
    description: NotRequired[str]
