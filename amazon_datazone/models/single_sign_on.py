from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_amazon_data_zone_domains_api import TypeAmazonDataZoneDomainsApiOrStr
from .enums.user_assignment import UserAssignmentOrStr


class SingleSignOn(SdkBaseModel):
    type_: Optional[TypeAmazonDataZoneDomainsApiOrStr] = Field(default=UNSET, alias="type")
    """The type of single sign-on in Amazon DataZone."""

    user_assignment: Optional[UserAssignmentOrStr] = Field(default=UNSET, alias="userAssignment")
    """The single sign-on user assignment in Amazon DataZone."""

    idc_instance_arn: Optional[str] = Field(default=UNSET, alias="idcInstanceArn")
    """The ARN of the IDC instance."""


class SingleSignOnDict(TypedDict):
    type_: NotRequired[TypeAmazonDataZoneDomainsApiOrStr]
    user_assignment: NotRequired[UserAssignmentOrStr]
    idc_instance_arn: NotRequired[str]
