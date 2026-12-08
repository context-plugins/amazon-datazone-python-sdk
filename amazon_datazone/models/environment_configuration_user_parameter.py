from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .environment_parameter import EnvironmentParameter, EnvironmentParameterDict
from .environment_resolved_account import EnvironmentResolvedAccount, EnvironmentResolvedAccountDict


class EnvironmentConfigurationUserParameter(SdkBaseModel):
    environment_id: Optional[str] = Field(default=UNSET, alias="environmentId")
    """The ID of the environment."""

    environment_resolved_account: Optional[EnvironmentResolvedAccount] = Field(
        default=UNSET, alias="environmentResolvedAccount"
    )
    environment_configuration_name: Optional[str] = Field(default=UNSET, alias="environmentConfigurationName")
    """The environment configuration name."""

    environment_parameters: Optional[list[EnvironmentParameter]] = Field(default=UNSET, alias="environmentParameters")
    """The environment parameters."""


class EnvironmentConfigurationUserParameterDict(TypedDict):
    environment_id: NotRequired[str]
    environment_resolved_account: NotRequired[EnvironmentResolvedAccountDict]
    environment_configuration_name: NotRequired[str]
    environment_parameters: NotRequired[list[EnvironmentParameterDict]]
