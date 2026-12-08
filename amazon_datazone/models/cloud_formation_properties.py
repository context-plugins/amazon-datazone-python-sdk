from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CloudFormationProperties(SdkBaseModel):
    template_url: str = Field(alias="templateUrl")
    """The template URL of the cloud formation provisioning properties of the environment blueprint."""


class CloudFormationPropertiesDict(TypedDict):
    template_url: str
