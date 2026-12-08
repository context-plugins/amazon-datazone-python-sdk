from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aws_account import AwsAccount, AwsAccountDict
from .enums.deployment_mode import DeploymentModeOrStr
from .environment_configuration_parameters_details import (
    EnvironmentConfigurationParametersDetails,
    EnvironmentConfigurationParametersDetailsDict,
)
from .region import Region, RegionDict


class EnvironmentConfiguration(SdkBaseModel):
    name: str
    """The environment name."""

    id: Optional[str] = UNSET
    """The environment ID."""

    environment_blueprint_id: str = Field(alias="environmentBlueprintId")
    """The environment blueprint ID."""

    description: Optional[str] = UNSET
    """The environment description."""

    deployment_mode: Optional[DeploymentModeOrStr] = Field(default=UNSET, alias="deploymentMode")
    """The deployment mode of the environment."""

    configuration_parameters: Optional[EnvironmentConfigurationParametersDetails] = Field(
        default=UNSET, alias="configurationParameters"
    )
    aws_account: Optional[AwsAccount] = Field(default=UNSET, alias="awsAccount")
    """Exactly one member is set."""

    account_pools: Optional[list[str]] = Field(default=UNSET, alias="accountPools")
    """The account pools used by a custom project profile."""

    aws_region: Optional[Region] = Field(default=UNSET, alias="awsRegion")
    """Exactly one member is set."""

    deployment_order: Optional[int] = Field(default=UNSET, alias="deploymentOrder")
    """The deployment order of the environment."""


class EnvironmentConfigurationDict(TypedDict):
    name: str
    id: NotRequired[str]
    environment_blueprint_id: str
    description: NotRequired[str]
    deployment_mode: NotRequired[DeploymentModeOrStr]
    configuration_parameters: NotRequired[EnvironmentConfigurationParametersDetailsDict]
    aws_account: NotRequired[AwsAccountDict]
    account_pools: NotRequired[list[str]]
    aws_region: NotRequired[RegionDict]
    deployment_order: NotRequired[int]
