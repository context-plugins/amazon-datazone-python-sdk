from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .environment_configuration_parameter import (
    EnvironmentConfigurationParameter,
    EnvironmentConfigurationParameterDict,
)


class EnvironmentConfigurationParametersDetails(SdkBaseModel):
    ssm_path: Optional[str] = Field(default=UNSET, alias="ssmPath")
    """Ssm path environment configuration parameters."""

    parameter_overrides: Optional[list[EnvironmentConfigurationParameter]] = Field(
        default=UNSET, alias="parameterOverrides"
    )
    """The parameter overrides."""

    resolved_parameters: Optional[list[EnvironmentConfigurationParameter]] = Field(
        default=UNSET, alias="resolvedParameters"
    )
    """The resolved environment configuration parameters."""


class EnvironmentConfigurationParametersDetailsDict(TypedDict):
    ssm_path: NotRequired[str]
    parameter_overrides: NotRequired[list[EnvironmentConfigurationParameterDict]]
    resolved_parameters: NotRequired[list[EnvironmentConfigurationParameterDict]]
