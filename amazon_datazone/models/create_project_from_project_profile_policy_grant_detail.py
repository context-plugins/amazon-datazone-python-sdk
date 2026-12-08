from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateProjectFromProjectProfilePolicyGrantDetail(SdkBaseModel):
    include_child_domain_units: Optional[bool] = Field(default=UNSET, alias="includeChildDomainUnits")
    """Specifies whether to include child domain units when creating a project from project profile policy grant
    details"""

    project_profiles: Optional[list[str]] = Field(default=UNSET, alias="projectProfiles")
    """Specifies project profiles when creating a project from project profile policy grant details"""


class CreateProjectFromProjectProfilePolicyGrantDetailDict(TypedDict):
    include_child_domain_units: NotRequired[bool]
    project_profiles: NotRequired[list[str]]
