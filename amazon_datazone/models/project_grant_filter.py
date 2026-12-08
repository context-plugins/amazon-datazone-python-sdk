from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_unit_filter_for_project import DomainUnitFilterForProject, DomainUnitFilterForProjectDict


class ProjectGrantFilter(SdkBaseModel):
    """Exactly one member is set."""

    domain_unit_filter: Optional[DomainUnitFilterForProject] = Field(default=UNSET, alias="domainUnitFilter")


class ProjectGrantFilterDict(TypedDict):
    domain_unit_filter: NotRequired[DomainUnitFilterForProjectDict]
