from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_environment_summary import StatusEnvironmentSummaryOrStr


class EnvironmentSummary(SdkBaseModel):
    project_id: str = Field(alias="projectId")
    """The identifier of the project in which the environment exists."""

    id: Optional[str] = UNSET
    """The identifier of the environment."""

    domain_id: str = Field(alias="domainId")
    """The identifier of the Amazon DataZone domain in which the environment exists."""

    created_by: str = Field(alias="createdBy")
    """The Amazon DataZone user who created the environment."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the environment was created."""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """The timestamp of when the environment was updated."""

    name: str
    """The name of the environment."""

    description: Optional[str] = UNSET
    """The description of the environment."""

    environment_profile_id: Optional[str] = Field(default=UNSET, alias="environmentProfileId")
    """The identifier of the environment profile with which the environment was created."""

    aws_account_id: Optional[str] = Field(default=UNSET, alias="awsAccountId")
    """The identifier of the Amazon Web Services account in which an environment exists."""

    aws_account_region: Optional[str] = Field(default=UNSET, alias="awsAccountRegion")
    """The Amazon Web Services Region in which an environment exists."""

    provider: str
    """The provider of the environment."""

    status: Optional[StatusEnvironmentSummaryOrStr] = UNSET
    """The status of the environment."""

    environment_configuration_id: Optional[str] = Field(default=UNSET, alias="environmentConfigurationId")
    """The configuration ID with which the environment is created."""

    environment_configuration_name: Optional[str] = Field(default=UNSET, alias="environmentConfigurationName")
    """The configuration name with which the environment is created."""


class EnvironmentSummaryDict(TypedDict):
    project_id: str
    id: NotRequired[str]
    domain_id: str
    created_by: str
    created_at: NotRequired[str]
    updated_at: NotRequired[str]
    name: str
    description: NotRequired[str]
    environment_profile_id: NotRequired[str]
    aws_account_id: NotRequired[str]
    aws_account_region: NotRequired[str]
    provider: str
    status: NotRequired[StatusEnvironmentSummaryOrStr]
    environment_configuration_id: NotRequired[str]
    environment_configuration_name: NotRequired[str]
