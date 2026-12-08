from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VpcPropertiesInput(SdkBaseModel):
    vpc_id: str = Field(alias="vpcId")
    """The identifier of the VPC. Must match the pattern ^vpc-[a-z0-9]+$. Maximum length of 32."""

    subnet_ids: list[str] = Field(alias="subnetIds")
    """The subnet IDs of the VPC connection. You can specify between 1 and 16 subnet IDs."""

    security_group_id: Optional[str] = Field(default=UNSET, alias="securityGroupId")
    """The security group ID of the VPC connection. Must match the pattern ^sg-[a-z0-9]+$. Maximum length of 32."""


class VpcPropertiesInputDict(TypedDict):
    vpc_id: str
    subnet_ids: list[str]
    security_group_id: NotRequired[str]
