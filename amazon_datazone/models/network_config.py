from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.network_access_type import NetworkAccessTypeOrStr


class NetworkConfig(SdkBaseModel):
    network_access_type: NetworkAccessTypeOrStr = Field(alias="networkAccessType")
    """The network access type for the notebook run. Valid values are PUBLIC_INTERNET_ONLY and VPC_ONLY."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="vpcId")
    """The identifier of the VPC for the notebook run. This is required when the network access type is VPC_ONLY."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="subnetIds")
    """The identifiers of the subnets for the notebook run. You can specify up to 10 subnets."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="securityGroupIds")
    """The identifiers of the security groups for the notebook run. You can specify up to 5 security groups."""


class NetworkConfigDict(TypedDict):
    network_access_type: NetworkAccessTypeOrStr
    vpc_id: NotRequired[str]
    subnet_ids: NotRequired[list[str]]
    security_group_ids: NotRequired[list[str]]
