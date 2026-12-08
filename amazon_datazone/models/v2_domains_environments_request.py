from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .environment_parameter import EnvironmentParameter, EnvironmentParameterDict


class V2DomainsEnvironmentsRequest(SdkBaseModel):
    project_identifier: str = Field(alias="projectIdentifier")
    """The identifier of the Amazon DataZone project in which this environment is created."""

    description: Optional[str] = UNSET
    """The description of the Amazon DataZone environment."""

    name: str
    """The name of the Amazon DataZone environment."""

    environment_profile_identifier: Optional[str] = Field(default=UNSET, alias="environmentProfileIdentifier")
    """The identifier of the environment profile that is used to create this Amazon DataZone environment."""

    user_parameters: Optional[list[EnvironmentParameter]] = Field(default=UNSET, alias="userParameters")
    """The user parameters of this Amazon DataZone environment."""

    glossary_terms: Optional[list[str]] = Field(default=UNSET, alias="glossaryTerms")
    """The glossary terms that can be used in this Amazon DataZone environment."""

    environment_account_identifier: Optional[str] = Field(default=UNSET, alias="environmentAccountIdentifier")
    """The ID of the account in which the environment is being created."""

    environment_account_region: Optional[str] = Field(default=UNSET, alias="environmentAccountRegion")
    """The region of the account in which the environment is being created."""

    environment_blueprint_identifier: Optional[str] = Field(default=UNSET, alias="environmentBlueprintIdentifier")
    """The ID of the blueprint with which the environment is being created. This parameter is only valid for V1 domains.
    If provided for a V2 domain, the service returns a ValidationException."""

    deployment_order: Optional[int] = Field(default=UNSET, alias="deploymentOrder")
    """The deployment order of the environment."""

    environment_configuration_id: Optional[str] = Field(default=UNSET, alias="environmentConfigurationId")
    """The configuration ID of the environment."""

    environment_configuration_name: Optional[str] = Field(default=UNSET, alias="environmentConfigurationName")
    """The configuration name of the environment."""


class V2DomainsEnvironmentsRequestDict(TypedDict):
    project_identifier: str
    description: NotRequired[str]
    name: str
    environment_profile_identifier: NotRequired[str]
    user_parameters: NotRequired[list[EnvironmentParameterDict]]
    glossary_terms: NotRequired[list[str]]
    environment_account_identifier: NotRequired[str]
    environment_account_region: NotRequired[str]
    environment_blueprint_identifier: NotRequired[str]
    deployment_order: NotRequired[int]
    environment_configuration_id: NotRequired[str]
    environment_configuration_name: NotRequired[str]
