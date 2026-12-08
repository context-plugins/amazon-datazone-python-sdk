from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_formation_properties import CloudFormationProperties, CloudFormationPropertiesDict


class ProvisioningProperties(SdkBaseModel):
    """Exactly one member is set."""

    cloud_formation: Optional[CloudFormationProperties] = Field(default=UNSET, alias="cloudFormation")


class ProvisioningPropertiesDict(TypedDict):
    cloud_formation: NotRequired[CloudFormationPropertiesDict]
