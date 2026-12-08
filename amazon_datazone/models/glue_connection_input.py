from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authentication_configuration_input import AuthenticationConfigurationInput, AuthenticationConfigurationInputDict
from .enums.connection_type import ConnectionTypeOrStr
from .enums.validate_for_compute_environment import ValidateForComputeEnvironmentOrStr
from .physical_connection_requirements import PhysicalConnectionRequirements, PhysicalConnectionRequirementsDict


class GlueConnectionInput(SdkBaseModel):
    connection_properties: Optional[dict[str, str]] = Field(default=UNSET, alias="connectionProperties")
    """The connection properties of the Amazon Web Services Glue connection."""

    physical_connection_requirements: Optional[PhysicalConnectionRequirements] = Field(
        default=UNSET, alias="physicalConnectionRequirements"
    )
    name: Optional[str] = UNSET
    """The name of the Amazon Web Services Glue connection."""

    description: Optional[str] = UNSET
    """The description of the Amazon Web Services Glue connection."""

    connection_type: Optional[ConnectionTypeOrStr] = Field(default=UNSET, alias="connectionType")
    """The connection type of the Amazon Web Services Glue connection."""

    match_criteria: Optional[str] = Field(default=UNSET, alias="matchCriteria")
    """The match criteria of the Amazon Web Services Glue connection."""

    validate_credentials: Optional[bool] = Field(default=UNSET, alias="validateCredentials")
    """Speciefies whether to validate credentials of the Amazon Web Services Glue connection."""

    validate_for_compute_environments: Optional[list[ValidateForComputeEnvironmentOrStr]] = Field(
        default=UNSET, alias="validateForComputeEnvironments"
    )
    """Speciefies whether to validate for compute environments of the Amazon Web Services Glue connection."""

    spark_properties: Optional[dict[str, str]] = Field(default=UNSET, alias="sparkProperties")
    """The Spark properties of the Amazon Web Services Glue connection."""

    athena_properties: Optional[dict[str, str]] = Field(default=UNSET, alias="athenaProperties")
    """The Amazon Athena properties of the Amazon Web Services Glue connection."""

    python_properties: Optional[dict[str, str]] = Field(default=UNSET, alias="pythonProperties")
    """The Python properties of the Amazon Web Services Glue connection."""

    authentication_configuration: Optional[AuthenticationConfigurationInput] = Field(
        default=UNSET, alias="authenticationConfiguration"
    )


class GlueConnectionInputDict(TypedDict):
    connection_properties: NotRequired[dict[str, str]]
    physical_connection_requirements: NotRequired[PhysicalConnectionRequirementsDict]
    name: NotRequired[str]
    description: NotRequired[str]
    connection_type: NotRequired[ConnectionTypeOrStr]
    match_criteria: NotRequired[str]
    validate_credentials: NotRequired[bool]
    validate_for_compute_environments: NotRequired[list[ValidateForComputeEnvironmentOrStr]]
    spark_properties: NotRequired[dict[str, str]]
    athena_properties: NotRequired[dict[str, str]]
    python_properties: NotRequired[dict[str, str]]
    authentication_configuration: NotRequired[AuthenticationConfigurationInputDict]
