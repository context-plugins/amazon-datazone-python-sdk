from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .environment_parameter import EnvironmentParameter, EnvironmentParameterDict


class V2DomainsEnvironmentProfilesRequest(SdkBaseModel):
    name: str
    """The name of this Amazon DataZone environment profile."""

    description: Optional[str] = UNSET
    """The description of this Amazon DataZone environment profile."""

    environment_blueprint_identifier: str = Field(alias="environmentBlueprintIdentifier")
    """The ID of the blueprint with which this environment profile is created."""

    project_identifier: str = Field(alias="projectIdentifier")
    """The identifier of the project in which to create the environment profile."""

    user_parameters: Optional[list[EnvironmentParameter]] = Field(default=UNSET, alias="userParameters")
    """The user parameters of this Amazon DataZone environment profile."""

    aws_account_id: Optional[str] = Field(default=UNSET, alias="awsAccountId")
    """The Amazon Web Services account in which the Amazon DataZone environment is created."""

    aws_account_region: Optional[str] = Field(default=UNSET, alias="awsAccountRegion")
    """The Amazon Web Services region in which this environment profile is created."""


class V2DomainsEnvironmentProfilesRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    environment_blueprint_identifier: str
    project_identifier: str
    user_parameters: NotRequired[list[EnvironmentParameterDict]]
    aws_account_id: NotRequired[str]
    aws_account_region: NotRequired[str]
