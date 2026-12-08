from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_parameters import ActionParameters, ActionParametersDict


class V2DomainsEnvironmentsActionsRequest(SdkBaseModel):
    name: str
    """The name of the environment action."""

    parameters: ActionParameters
    """Exactly one member is set."""

    description: Optional[str] = UNSET
    """The description of the environment action that is being created in the environment."""


class V2DomainsEnvironmentsActionsRequestDict(TypedDict):
    name: str
    parameters: ActionParametersDict
    description: NotRequired[str]
