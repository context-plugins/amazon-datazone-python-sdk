from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .environment_parameter import EnvironmentParameter, EnvironmentParameterDict


class V2DomainsEnvironmentsRequestUpdateEnvironment(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name to be updated as part of the UpdateEnvironment action."""

    description: Optional[str] = UNSET
    """The description to be updated as part of the UpdateEnvironment action."""

    glossary_terms: Optional[list[str]] = Field(default=UNSET, alias="glossaryTerms")
    """The glossary terms to be updated as part of the UpdateEnvironment action."""

    blueprint_version: Optional[str] = Field(default=UNSET, alias="blueprintVersion")
    """The blueprint version to which the environment should be updated. You can only specify the following string for
    this parameter: latest."""

    user_parameters: Optional[list[EnvironmentParameter]] = Field(default=UNSET, alias="userParameters")
    """The user parameters of the environment."""

    environment_configuration_name: Optional[str] = Field(default=UNSET, alias="environmentConfigurationName")
    """The configuration name of the environment."""


class V2DomainsEnvironmentsRequestUpdateEnvironmentDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    glossary_terms: NotRequired[list[str]]
    blueprint_version: NotRequired[str]
    user_parameters: NotRequired[list[EnvironmentParameterDict]]
    environment_configuration_name: NotRequired[str]
