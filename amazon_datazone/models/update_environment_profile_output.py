from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_parameter import CustomParameter, CustomParameterDict


class UpdateEnvironmentProfileOutput(SdkBaseModel):
    id: str
    """The identifier of the environment profile that is to be udpated."""

    domain_id: str = Field(alias="domainId")
    """The identifier of the Amazon DataZone domain in which the environment profile is to be updated."""

    aws_account_id: Optional[str] = Field(default=UNSET, alias="awsAccountId")
    """The Amazon Web Services account in which a specified environment profile is to be udpated."""

    aws_account_region: Optional[str] = Field(default=UNSET, alias="awsAccountRegion")
    """The Amazon Web Services Region in which a specified environment profile is to be updated."""

    created_by: str = Field(alias="createdBy")
    """The Amazon DataZone user who created the environment profile."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the environment profile was created."""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """The timestamp of when the environment profile was updated."""

    name: str
    """The name to be updated as part of the UpdateEnvironmentProfile action."""

    description: Optional[str] = UNSET
    """The description to be updated as part of the UpdateEnvironmentProfile action."""

    environment_blueprint_id: str = Field(alias="environmentBlueprintId")
    """The identifier of the blueprint of the environment profile that is to be updated."""

    project_id: Optional[str] = Field(default=UNSET, alias="projectId")
    """The identifier of the project of the environment profile that is to be updated."""

    user_parameters: Optional[list[CustomParameter]] = Field(default=UNSET, alias="userParameters")
    """The user parameters to be updated as part of the UpdateEnvironmentProfile action."""


class UpdateEnvironmentProfileOutputDict(TypedDict):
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
