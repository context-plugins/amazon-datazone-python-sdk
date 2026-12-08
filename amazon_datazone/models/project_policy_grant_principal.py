from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.project_designation import ProjectDesignationOrStr
from .project_grant_filter import ProjectGrantFilter, ProjectGrantFilterDict


class ProjectPolicyGrantPrincipal(SdkBaseModel):
    project_designation: ProjectDesignationOrStr = Field(alias="projectDesignation")
    """The project designation of the project policy grant principal."""

    user_created_designation_id: Optional[str] = Field(default=UNSET, alias="userCreatedDesignationId")
    """The ID of the user-created designation granted to the project principal. Required when projectDesignation is
    USER_CREATED_DESIGNATION; must not be provided otherwise."""

    project_identifier: Optional[str] = Field(default=UNSET, alias="projectIdentifier")
    """The project ID of the project policy grant principal."""

    project_grant_filter: Optional[ProjectGrantFilter] = Field(default=UNSET, alias="projectGrantFilter")
    """Exactly one member is set."""


class ProjectPolicyGrantPrincipalDict(TypedDict):
    project_designation: ProjectDesignationOrStr
    user_created_designation_id: NotRequired[str]
    project_identifier: NotRequired[str]
    project_grant_filter: NotRequired[ProjectGrantFilterDict]
