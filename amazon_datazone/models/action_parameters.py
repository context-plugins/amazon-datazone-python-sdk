from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aws_console_link_parameters import AwsConsoleLinkParameters, AwsConsoleLinkParametersDict


class ActionParameters(SdkBaseModel):
    """Exactly one member is set."""

    aws_console_link: Optional[AwsConsoleLinkParameters] = Field(default=UNSET, alias="awsConsoleLink")


class ActionParametersDict(TypedDict):
    aws_console_link: NotRequired[AwsConsoleLinkParametersDict]
