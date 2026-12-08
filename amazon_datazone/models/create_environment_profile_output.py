from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_parameter import CustomParameter, CustomParameterDict


class CreateEnvironmentProfileOutput(SdkBaseModel):
    id: str
    """The ID of this Amazon DataZone environment profile."""

    domain_id: str = Field(alias="domainId")
    """The ID of the Amazon DataZone domain in which this environment profile is created."""

    aws_account_id: Optional[str] = Field(default=UNSET, alias="awsAccountId")
    """The Amazon Web Services account ID in which this Amazon DataZone environment profile is created."""

    aws_account_region: Optional[str] = Field(default=UNSET, alias="awsAccountRegion")
    """The Amazon Web Services region in which this Amazon DataZone environment profile is created."""

    created_by: str = Field(alias="createdBy")
    """The Amazon DataZone user who created this environment profile."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when this environment profile was created."""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """The timestamp of when this environment profile was updated."""

    name: str
    """The name of this Amazon DataZone environment profile."""

    description: Optional[str] = UNSET
    """The description of this Amazon DataZone environment profile."""

    environment_blueprint_id: str = Field(alias="environmentBlueprintId")
    """The ID of the blueprint with which this environment profile is created."""

    project_id: Optional[str] = Field(default=UNSET, alias="projectId")
    """The ID of the Amazon DataZone project in which this environment profile is created."""

    user_parameters: Optional[list[CustomParameter]] = Field(default=UNSET, alias="userParameters")
    """The user parameters of this Amazon DataZone environment profile."""


class CreateEnvironmentProfileOutputDict(TypedDict):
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
    user_parameters: NotRequired[list[CustomParameterDict]]
