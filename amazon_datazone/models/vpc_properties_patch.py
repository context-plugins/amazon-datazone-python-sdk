from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VpcPropertiesPatch(SdkBaseModel):
    vpc_id: Optional[str] = Field(default=UNSET, alias="vpcId")
    """The identifier of the VPC."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="subnetIds")
    """The subnet IDs of the VPC connection."""

    security_group_id: Optional[str] = Field(default=UNSET, alias="securityGroupId")
    """The security group ID of the VPC connection."""


class VpcPropertiesPatchDict(TypedDict):
    vpc_id: NotRequired[str]
    subnet_ids: NotRequired[list[str]]
    security_group_id: NotRequired[str]
