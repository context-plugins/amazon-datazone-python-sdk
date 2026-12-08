from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_vpc_properties_output import StatusVpcPropertiesOutputOrStr


class VpcPropertiesOutput(SdkBaseModel):
    vpc_id: str = Field(alias="vpcId")
    """The identifier of the VPC."""

    subnet_ids: list[str] = Field(alias="subnetIds")
    """The subnet IDs of the VPC connection."""

    status: StatusVpcPropertiesOutputOrStr
    """The status of the VPC connection."""

    security_group_id: Optional[str] = Field(default=UNSET, alias="securityGroupId")
    """The security group ID of the VPC connection."""

    glue_connection_names: Optional[list[str]] = Field(default=UNSET, alias="glueConnectionNames")
    """The Amazon Web Services Glue connection names associated with the VPC connection."""


class VpcPropertiesOutputDict(TypedDict):
    vpc_id: str
    subnet_ids: list[str]
    status: StatusVpcPropertiesOutputOrStr
    security_group_id: NotRequired[str]
    glue_connection_names: NotRequired[list[str]]
