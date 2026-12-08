from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authentication_configuration import AuthenticationConfiguration, AuthenticationConfigurationDict
from .enums.compatible_compute_environment import CompatibleComputeEnvironmentOrStr
from .enums.connection_type_glue_connection import ConnectionTypeGlueConnectionOrStr
from .enums.status_glue_connection import StatusGlueConnectionOrStr
from .physical_connection_requirements import PhysicalConnectionRequirements, PhysicalConnectionRequirementsDict


class GlueConnection(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the Amazon Web Services Glue connection."""

    description: Optional[str] = UNSET
    """The description of the Amazon Web Services Glue connection."""

    connection_type: Optional[ConnectionTypeGlueConnectionOrStr] = Field(default=UNSET, alias="connectionType")
    """The type of the Amazon Web Services Glue connection."""

    match_criteria: Optional[list[str]] = Field(default=UNSET, alias="matchCriteria")
    """The match criteria of the Amazon Web Services Glue connection."""

    connection_properties: Optional[dict[str, str]] = Field(default=UNSET, alias="connectionProperties")
    """The properties of the Amazon Web Services Glue connection."""

    spark_properties: Optional[dict[str, str]] = Field(default=UNSET, alias="sparkProperties")
    """The Spark properties of the Amazon Web Services Glue connection."""

    athena_properties: Optional[dict[str, str]] = Field(default=UNSET, alias="athenaProperties")
    """The Amazon Athena properties of the Amazon Web Services Glue connection."""

    python_properties: Optional[dict[str, str]] = Field(default=UNSET, alias="pythonProperties")
    """The Python properties of the Amazon Web Services Glue connection."""

    physical_connection_requirements: Optional[PhysicalConnectionRequirements] = Field(
        default=UNSET, alias="physicalConnectionRequirements"
    )
    creation_time: Optional[str] = Field(default=UNSET, alias="creationTime")
    """The creation time of the Amazon Web Services Glue connection."""

    last_updated_time: Optional[str] = Field(default=UNSET, alias="lastUpdatedTime")
    """The timestamp at which the Amazon Web Services Glue connection was last updated."""

    last_updated_by: Optional[str] = Field(default=UNSET, alias="lastUpdatedBy")
    """The user who last updated the Amazon Web Services Glue connection."""

    status: Optional[StatusGlueConnectionOrStr] = UNSET
    """The status of the Amazon Web Services Glue connection."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """The status reason of the Amazon Web Services Glue connection."""

    last_connection_validation_time: Optional[str] = Field(default=UNSET, alias="lastConnectionValidationTime")
    """The last validation time of the Amazon Web Services Glue connection."""

    authentication_configuration: Optional[AuthenticationConfiguration] = Field(
        default=UNSET, alias="authenticationConfiguration"
    )
    connection_schema_version: Optional[int] = Field(default=UNSET, alias="connectionSchemaVersion")
    """The connection schema version of the Amazon Web Services Glue connection."""

    compatible_compute_environments: Optional[list[CompatibleComputeEnvironmentOrStr]] = Field(
        default=UNSET, alias="compatibleComputeEnvironments"
    )
    """The compatible compute environments of the Amazon Web Services Glue connection."""


class GlueConnectionDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    connection_type: NotRequired[ConnectionTypeGlueConnectionOrStr]
    match_criteria: NotRequired[list[str]]
    connection_properties: NotRequired[dict[str, str]]
    spark_properties: NotRequired[dict[str, str]]
    athena_properties: NotRequired[dict[str, str]]
    python_properties: NotRequired[dict[str, str]]
    physical_connection_requirements: NotRequired[PhysicalConnectionRequirementsDict]
    creation_time: NotRequired[str]
    last_updated_time: NotRequired[str]
    last_updated_by: NotRequired[str]
    status: NotRequired[StatusGlueConnectionOrStr]
    status_reason: NotRequired[str]
    last_connection_validation_time: NotRequired[str]
    authentication_configuration: NotRequired[AuthenticationConfigurationDict]
    connection_schema_version: NotRequired[int]
    compatible_compute_environments: NotRequired[list[CompatibleComputeEnvironmentOrStr]]
