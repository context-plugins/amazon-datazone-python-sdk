from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_parameters import ActionParameters, ActionParametersDict


class GetEnvironmentActionOutput(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The ID of the Amazon DataZone domain in which the environment action lives."""

    environment_id: str = Field(alias="environmentId")
    """The environment ID of the environment action."""

    id: str
    """The ID of the environment action."""

    name: str
    """The name of the environment action."""

    parameters: ActionParameters
    """Exactly one member is set."""

    description: Optional[str] = UNSET
    """The description of the environment action."""


class GetEnvironmentActionOutputDict(TypedDict):
    domain_id: str
    environment_id: str
    id: str
    name: str
    parameters: ActionParametersDict
    description: NotRequired[str]
