from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EnvironmentProfileSummary(SdkBaseModel):
    id: str
    """The identifier of the environment profile."""

    domain_id: str = Field(alias="domainId")
    """The identifier of the Amazon DataZone domain in which the environment profile exists."""

    aws_account_id: Optional[str] = Field(default=UNSET, alias="awsAccountId")
    """The identifier of an Amazon Web Services account in which an environment profile exists."""

    aws_account_region: Optional[str] = Field(default=UNSET, alias="awsAccountRegion")
    """The Amazon Web Services Region in which an environment profile exists."""

    created_by: str = Field(alias="createdBy")
    """The Amazon DataZone user who created the environment profile."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when an environment profile was created."""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """The timestamp of when the environment profile was updated."""

    name: str
    """The name of the environment profile."""

    description: Optional[str] = UNSET
    """The description of the environment profile."""

    environment_blueprint_id: str = Field(alias="environmentBlueprintId")
    """The identifier of a blueprint with which an environment profile is created."""

    project_id: Optional[str] = Field(default=UNSET, alias="projectId")
    """The identifier of a project in which an environment profile exists."""


class EnvironmentProfileSummaryDict(TypedDict):
    id: str
    domain_id: str
    aws_account_id: NotRequired[str]
    aws_account_region: NotRequired[str]
    created_by: str
    created_at: NotRequired[str]
    updated_at: NotRequired[str]
    name: str
    description: NotRequired[str]
    environment_blueprint_id: str
    project_id: NotRequired[str]
