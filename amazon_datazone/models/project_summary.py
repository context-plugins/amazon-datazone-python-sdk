from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.project_status_variant_uyysya import ProjectStatusVariantUyysyaOrStr
from .project_deletion_error import ProjectDeletionError, ProjectDeletionErrorDict


class ProjectSummary(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The identifier of a Amazon DataZone domain where the project exists."""

    id: str
    """The identifier of a project."""

    name: str
    """The name of a project."""

    description: Optional[str] = UNSET
    """The description of a project."""

    project_status: Optional[ProjectStatusVariantUyysyaOrStr] = Field(default=UNSET, alias="projectStatus")
    """The status of the project."""

    failure_reasons: Optional[list[ProjectDeletionError]] = Field(default=UNSET, alias="failureReasons")
    """Specifies the error message that is returned if the operation cannot be successfully completed."""

    created_by: str = Field(alias="createdBy")
    """The Amazon DataZone user who created the project."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when a project was created."""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """The timestamp of when the project was updated."""

    domain_unit_id: Optional[str] = Field(default=UNSET, alias="domainUnitId")
    """The ID of the domain unit."""

    project_category: Optional[str] = Field(default=UNSET, alias="projectCategory")
    """The category of the project."""


class ProjectSummaryDict(TypedDict):
    domain_id: str
    id: str
    name: str
    description: NotRequired[str]
    project_status: NotRequired[ProjectStatusVariantUyysyaOrStr]
    failure_reasons: NotRequired[list[ProjectDeletionErrorDict]]
    created_by: str
    created_at: NotRequired[str]
    updated_at: NotRequired[str]
    domain_unit_id: NotRequired[str]
    project_category: NotRequired[str]
