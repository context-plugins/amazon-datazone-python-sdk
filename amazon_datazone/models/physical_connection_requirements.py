from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PhysicalConnectionRequirements(SdkBaseModel):
    subnet_id: Optional[str] = Field(default=UNSET, alias="subnetId")
    """The subnet ID of the physical connection requirements of a connection."""

    subnet_id_list: Optional[list[str]] = Field(default=UNSET, alias="subnetIdList")
    """The subnet ID list of the physical connection requirements of a connection."""

    security_group_id_list: Optional[list[str]] = Field(default=UNSET, alias="securityGroupIdList")
    """The group ID list of the physical connection requirements of a connection."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="availabilityZone")
    """The availability zone of the physical connection requirements of a connection."""


class PhysicalConnectionRequirementsDict(TypedDict):
    subnet_id: NotRequired[str]
    subnet_id_list: NotRequired[list[str]]
    security_group_id_list: NotRequired[list[str]]
    availability_zone: NotRequired[str]
