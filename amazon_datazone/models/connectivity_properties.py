from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authentication_configuration_input import AuthenticationConfigurationInput, AuthenticationConfigurationInputDict
from .enums.validate_for_compute_environment import ValidateForComputeEnvironmentOrStr
from .physical_connection_requirements import PhysicalConnectionRequirements, PhysicalConnectionRequirementsDict


class ConnectivityProperties(SdkBaseModel):
    connection_properties: Optional[dict[str, str]] = Field(default=UNSET, alias="connectionProperties")
    """The connection properties for this configuration."""

    physical_connection_requirements: Optional[PhysicalConnectionRequirements] = Field(
        default=UNSET, alias="physicalConnectionRequirements"
    )
    name: Optional[str] = UNSET
    """The name of the connectivity configuration."""

    description: Optional[str] = UNSET
    """The description of the connectivity configuration."""

    validate_credentials: Optional[bool] = Field(default=UNSET, alias="validateCredentials")
    """Specifies whether to validate credentials for the connectivity configuration. Defaults to true if not
    specified."""

    validate_for_compute_environments: Optional[list[ValidateForComputeEnvironmentOrStr]] = Field(
        default=UNSET, alias="validateForComputeEnvironments"
    )
    """The compute environments to use when validating connectivity. The service validates that the connection is
    reachable from each specified environment."""

    spark_properties: Optional[dict[str, str]] = Field(default=UNSET, alias="sparkProperties")
    """The Spark properties for this configuration."""

    athena_properties: Optional[dict[str, str]] = Field(default=UNSET, alias="athenaProperties")
    """The Athena properties for this configuration."""

    python_properties: Optional[dict[str, str]] = Field(default=UNSET, alias="pythonProperties")
    """The Python properties for this configuration."""

    authentication_configuration: Optional[AuthenticationConfigurationInput] = Field(
        default=UNSET, alias="authenticationConfiguration"
    )


class ConnectivityPropertiesDict(TypedDict):
    connection_properties: NotRequired[dict[str, str]]
    physical_connection_requirements: NotRequired[PhysicalConnectionRequirementsDict]
    name: NotRequired[str]
    description: NotRequired[str]
    validate_credentials: NotRequired[bool]
    validate_for_compute_environments: NotRequired[list[ValidateForComputeEnvironmentOrStr]]
    spark_properties: NotRequired[dict[str, str]]
    athena_properties: NotRequired[dict[str, str]]
    python_properties: NotRequired[dict[str, str]]
    authentication_configuration: NotRequired[AuthenticationConfigurationInputDict]
