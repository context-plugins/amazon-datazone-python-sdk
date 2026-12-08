from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configurable_action_parameter import ConfigurableActionParameter, ConfigurableActionParameterDict
from .enums.auth_model import AuthModelOrStr


class ConfigurableEnvironmentAction(SdkBaseModel):
    type_: str = Field(alias="type")
    """The type of a configurable action in a Amazon DataZone environment."""

    auth: Optional[AuthModelOrStr] = UNSET
    """The authentication type of a configurable action of a Amazon DataZone environment."""

    parameters: list[ConfigurableActionParameter]
    """The parameters of a configurable action in a Amazon DataZone environment."""


class ConfigurableEnvironmentActionDict(TypedDict):
    type_: str
    auth: NotRequired[AuthModelOrStr]
    parameters: list[ConfigurableActionParameterDict]
