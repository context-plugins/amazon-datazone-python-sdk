from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .environment_parameter import EnvironmentParameter, EnvironmentParameterDict


class V2DomainsEnvironmentProfilesRequestUpdateEnvironmentProfile(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name to be updated as part of the UpdateEnvironmentProfile action."""

    description: Optional[str] = UNSET
    """The description to be updated as part of the UpdateEnvironmentProfile action."""

    user_parameters: Optional[list[EnvironmentParameter]] = Field(default=UNSET, alias="userParameters")
    """The user parameters to be updated as part of the UpdateEnvironmentProfile action."""

    aws_account_id: Optional[str] = Field(default=UNSET, alias="awsAccountId")
    """The Amazon Web Services account in which a specified environment profile is to be udpated."""

    aws_account_region: Optional[str] = Field(default=UNSET, alias="awsAccountRegion")
    """The Amazon Web Services Region in which a specified environment profile is to be updated."""


class V2DomainsEnvironmentProfilesRequestUpdateEnvironmentProfileDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    user_parameters: NotRequired[list[EnvironmentParameterDict]]
    aws_account_id: NotRequired[str]
    aws_account_region: NotRequired[str]
